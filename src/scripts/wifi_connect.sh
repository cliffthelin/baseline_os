#!/bin/busybox sh
# Usage: wifi_connect.sh <SSID> <PASSWORD>

SSID="$1"
PASS="$2"
IFACE="wlan0" # Default, might need auto-detection

if [ -z "$SSID" ]; then
    echo "Usage: $0 <SSID> [PASSWORD]"
    exit 1
fi

echo "Generating config for $SSID..."
if [ -z "$PASS" ]; then
    # Open network
    echo "network={
    ssid=\"$SSID\"
    key_mgmt=NONE
}" > /tmp/wpa_supplicant.conf
else
    # WPA2
    wpa_passphrase "$SSID" "$PASS" > /tmp/wpa_supplicant.conf
fi

echo "Killing old wpa_supplicant..."
killall wpa_supplicant 2>/dev/null

echo "Starting wpa_supplicant..."
wpa_supplicant -B -i "$IFACE" -c /tmp/wpa_supplicant.conf -D nl80211,wext

echo "Waiting for association..."
sleep 5

echo "Requesting IP with udhcpc..."
udhcpc -i "$IFACE" -b

if [ $? -eq 0 ]; then
    echo "Connection Successful!"
else
    echo "DHCP Failed."
fi
