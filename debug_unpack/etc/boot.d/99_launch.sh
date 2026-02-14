#!/bin/sh
# Module 99: App Launch Loop

echo "[ INFO ] Entering Main Application Loop..."

while true; do
    echo "----------------------------------------"
    echo "Launching User Interface..."
    
    # Try KMSCON first if available and we are on seat0
    if [ -x /bin/kmscon ]; then
        echo "Attempting KMSCON launch..." >> "$LOG_FILE"
        TERM=xterm-256color /bin/kmscon --seat seat0 --debug --no-switchvt --login /bin/launch_session.sh
        RET=$?
    else
        # Fallback to direct Python
        echo "KMSCON missing, using direct TTY." >> "$LOG_FILE"
        if [ -x /bin/cttyhack ]; then
            /bin/cttyhack /opt/python/bin/python3 /app/baseline.py
        else
            /opt/python/bin/python3 /app/baseline.py
        fi
        RET=$?
    fi
    
    echo "Main Application exited with code $RET."
    if [ $RET -ne 0 ]; then
        failsafe "Application Crash (Code $RET)"
    fi
    
    echo "Respawning in 3 seconds..."
    sleep 3
done
