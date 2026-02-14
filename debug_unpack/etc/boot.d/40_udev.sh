#!/bin/sh
# Module 40: Udev Initialization

if [ -x /usr/lib/systemd/systemd-udevd ]; then
    run_step "Starting Udev Daemon" /usr/lib/systemd/systemd-udevd --daemon --resolve-names=never
    run_step "Triggering Udev Events" /bin/udevadm trigger --action=add
    run_step "Settling Udev" /bin/udevadm settle
else
    echo "WARN: systemd-udevd not found, skipping." >> "$LOG_FILE"
fi
