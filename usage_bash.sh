#!/bin/bash
echo "=== CPU Usage ==="
ps -eo user,%cpu,%mem,comm --sort=-%cpu | head -20

echo "=== Memory Usage ==="
free -h | awk '/^Mem:/ {print $2,$3,$7}'

echo "=== Disk Usage ==="
df -h --output=source,size,used,avail,target | grep "^/dev/*"