#!/bin/sh
# Module 99: App Launch Loop

echo "[ INFO ] Entering Main Application Loop..."

while true; do
    echo "----------------------------------------"
    echo "Launching User Interface..."
    
    # Try KMSCON first if available and we are on seat0
    # BUT: If we are debugging on Serial Console (ttyS0), KMSCON won't show anything.
    # Check /proc/cmdline for console=ttyS0 as the primary (last) console.
    # Check Display Engine Preference (from User Settings)
    USE_KMSCON=1
    DISPLAY_ENGINE="auto"
    if [ -f /userdata/settings.json ]; then
        # Check for "display_engine": "tui"
        if grep -qE '"display_engine"\s*:\s*"tui"' /userdata/settings.json; then
            DISPLAY_ENGINE="tui"
        fi
    fi
    
    if [ "$DISPLAY_ENGINE" = "tui" ]; then
        echo "User Preference: Force TUI (No KMSCON)." >> "$LOG_FILE"
        USE_KMSCON=0
    fi

    # Also check Serial Console (ttyS0)
    if grep -q "console=ttyS0" /proc/cmdline; then
        # Check if ttyS0 is the LAST console arg (simple heuristic: appears after tty0)
        # Or just checking if it is present and we are in a debug environment
        echo "Serial Console detected. Skipping KMSCON to allow debug TUI." >> "$LOG_FILE"
        USE_KMSCON=0
    fi

    if [ -x /bin/kmscon ] && [ "$USE_KMSCON" -eq 1 ]; then
        echo "Attempting KMSCON launch..." >> "$LOG_FILE"
        
        # Auto-detect resolution for High DPI scaling
        FONT_SIZE=14 # Default improved sizing
        RES_X=0
        
        # Try generic sysfs framebuffer
        if [ -f /sys/class/graphics/fb0/virtual_size ]; then
            IFS=, read -r RES_X_RAW RES_Y_RAW < /sys/class/graphics/fb0/virtual_size
            RES_X=$RES_X_RAW
        # Fallback to fbset
        elif command -v fbset >/dev/null; then
            RES_X=$(fbset | grep 'geometry' | awk '{print $2}')
        fi
        
        # Scale factor based on width
        if [ "$RES_X" -ge 3200 ]; then
            echo "High DPI Display Detected (${RES_X}px). Scaling UI (32pt)..." >> "$LOG_FILE"
            FONT_SIZE=32
        elif [ "$RES_X" -ge 2100 ]; then
             echo "2K Display Detected (${RES_X}px). Scaling UI (24pt)..." >> "$LOG_FILE"
             FONT_SIZE=24
        elif [ "$RES_X" -ge 1600 ]; then
             echo "High Res Detected (${RES_X}px). Scaling UI (18pt)..." >> "$LOG_FILE"
             FONT_SIZE=18
        elif [ "$RES_X" -gt 0 ] && [ "$RES_X" -lt 1000 ]; then
             echo "CRITICAL: Low Resolution Detected (${RES_X}px). Enabling Safe Mode Alert." >> "$LOG_FILE"
             export BASELINE_SAFE_MODE=1
             export BASELINE_SAFE_REASON="Critical Low Resolution (${RES_X}px)"
        fi

        # Export resolution for App usage
        export BASELINE_RES_X=$RES_X
        # Try to get Y as well if available
        if [ "$RES_X_RAW" ] && [ "$RES_Y_RAW" ]; then
             export BASELINE_RES_Y=$RES_Y_RAW
        fi
        
        # Detect Color Depth
        if [ -f /sys/class/graphics/fb0/bits_per_pixel ]; then
            read RES_BPP < /sys/class/graphics/fb0/bits_per_pixel
        elif command -v fbset >/dev/null; then
             RES_BPP=$(fbset | grep 'geometry' | awk '{print $6}')
        else
            RES_BPP="?"
        fi
        export BASELINE_RES_BPP=$RES_BPP

        # Detect Active GPU Driver & Device Name
        GPU_INFO="Unknown"
        
        # Function to extract PCI slot from sysfs path
        get_pci_slot() {
            # Extracts pattern like 00:02.0 from path
            echo "$1" | grep -oE '[0-9a-f]{2}:[0-9a-f]{2}\.[0-9]' | tail -n1
        }
        
        if [ -d /sys/class/drm/card0/device ]; then
            DRIVER_PATH=$(readlink -f /sys/class/drm/card0/device/driver)
            DEVICE_PATH=$(readlink -f /sys/class/drm/card0/device)
            
            DRIVER=$(basename "$DRIVER_PATH")
            SLOT=$(get_pci_slot "$DEVICE_PATH")
            
            if command -v lspci >/dev/null && [ ! -z "$SLOT" ]; then
                # Get clean device name (e.g. "RTX 3070", "UHD Graphics")
                # lspci output format: "00:02.0 VGA compatible controller: Intel..."
                # We count fields to get description
                NAME=$(lspci -s "$SLOT" -mm | cut -d'"' -f4) # use -mm for machine readable quotes
                if [ -z "$NAME" ]; then
                     NAME=$(lspci -s "$SLOT" | cut -d: -f3- | sed 's/^\s*//')
                fi
                GPU_INFO="$NAME ($DRIVER)"
            else
                GPU_INFO="$DRIVER"
            fi
            
        elif [ -d /sys/class/graphics/fb0/device/driver ]; then
             GPU_INFO=$(basename $(readlink /sys/class/graphics/fb0/device/driver))
        fi
        
        export BASELINE_GPU_DRIVER="$GPU_INFO"

        TERM=xterm-256color /bin/kmscon --seat seat0 --debug --no-switchvt --font-size $FONT_SIZE --login /bin/launch_session.sh
        RET=$?
    else
        # Fallback to direct Python
        echo "KMSCON missing, using direct TTY." >> "$LOG_FILE"
        export BASELINE_SAFE_MODE=1 
        export BASELINE_SAFE_REASON="Display Engine Failure (Using TTY Fallback)"

        if [ -x /bin/cttyhack ]; then
            /bin/cttyhack /opt/python/bin/python3 /app/baseline.py
        else
            /opt/python/bin/python3 /app/baseline.py
        fi
        RET=$?
    fi
    
    # Handle Power Actions
    if [ $RET -eq 42 ]; then
        echo "Shutting down system..."
        poweroff -f
        exit 0
    elif [ $RET -eq 43 ]; then
        echo "Rebooting system..."
        reboot -f
        exit 0
    fi
    
    echo "Main Application exited with code $RET."
    if [ $RET -ne 0 ] && [ $RET -ne 44 ]; then
        failsafe "Application Crash (Code $RET)"
    fi
    
    echo "Respawning in 3 seconds..."
    sleep 3
done
