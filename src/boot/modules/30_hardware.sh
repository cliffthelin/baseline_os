#!/bin/sh
# Module 30: Hardware Detection

if [ -f /bin/lshw ]; then
    run_step "Harvesting Hardware Info" /bin/lshw -json > /tmp/lshw.json 2>/dev/null || true
else
    echo "WARN: lshw not found, skipping." >> "$LOG_FILE"
fi

# Start Mouse Daemon (GPM) for TUI support
if [ -x /sbin/gpm ]; then
    echo "Starting GPM..." >> "$LOG_FILE"
    /sbin/gpm -m /dev/input/mice -t exps2 &
    sleep 0.5
fi

# Create launch wrapper (We do this inside init to ensure it exists)
cat > /bin/launch_session.sh << 'SESSION_EOF'
#!/bin/busybox sh
set -x
exec 2>/tmp/session.log
echo "--- SESSION LAUNCH ---"
export TERM=xterm-256color
export LANG=C.UTF-8
export PYTHONUTF8=1
export BASELINE_LOG_LEVEL=DEBUG

# Mouse support
printf '\e[?1000h\e[?1002h\e[?1006h'

echo "Starting Baseline App..."
if /opt/python/bin/python3 -X utf8 /app/baseline.py; then
    exit 0
else
    EXIT_CODE=$?
    echo "App crashed: $EXIT_CODE"
    tail -n 20 /tmp/session.log
    sleep 5
    exit $EXIT_CODE
fi
SESSION_EOF
chmod +x /bin/launch_session.sh
