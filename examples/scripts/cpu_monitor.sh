#!/bin/bash

CPU=$(top -bn1 | grep "Cpu(s)" | awk '{print 100 - $8}')

echo "CPU Utilization: $CPU%"

if (($(echo "$CPU>10" | bc -l ))); then
     echo "WARNING: High CPU utilization!"
fi