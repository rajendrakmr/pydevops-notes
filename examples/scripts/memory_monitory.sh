#!/bin/bash

    MEMORY=$(free | awk '/Mem:/ {printf "%.2f", ($3/$2)*100}')

    echo "Memory Usage: $MEMORY%"

    # if [ "$MEMORY" -gt 70 ];then
    #     echo "ALERT: High memory utilization!"
    # fi

    if (( $(echo "$MEMORY > 80"| bc -l))); then
        echo "ALERT: High memory utilization!"

    fi