#!/bin/bash

# LOG_FILE="/home/rajendra/kind-cluster/pydevops-notes/examples/scripts/apache_2k.log"


# grep -in "Error" "$LOG_FILE"

LOG_FILE="/home/rajendra/kind-cluster/pydevops-notes/examples/scripts/apache_2k.zip"

zgrep -in "Error" "$LOG_FILE"