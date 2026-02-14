#!/bin/sh
# Module 50: Fonts

if [ -x /bin/fc-cache ]; then
    run_step "Generating Font Cache" /bin/fc-cache -fv
else
    echo "WARN: fc-cache not found, skipping." >> "$LOG_FILE"
fi
