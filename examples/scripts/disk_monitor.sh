#!/bin/bash

THRESOLD=80

df -P / | awk 'NR==2 {print $5}' | sed 's/%//' | while read USAGE
do
    echo "Disk Usage: $USAGE%"

    
    if (( USAGE > THRESHOLD )); then
         echo "ALERT: Disk usage is above 80%!"
    fi

done