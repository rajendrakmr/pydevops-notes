#!/usr/bin/env python3

import os
import json
from datetime import datetime
log_file = "app.log"
log_dir = "temp"
output_file="errorcount.json"

counts ={
    "WARN":0,
    "ERROR":0,
    "INFO":0
}
total_lines=0

output_files = {
    "WARN": "warn.log",
    "ERROR": "error.log",
    "INFO": "info.log"
}

 

if os.path.isfile(log_file) and os.access(log_file,os.R_OK): 
    with open(output_files["WARN"], "w") as warn_file, open(output_files["ERROR"], "w") as error_file, open(output_files["INFO"], "w") as info_file:
        destinations = {
            "WARN": warn_file,
            "ERROR": error_file,
            "INFO": info_file
        }
        with open(log_file,'r') as file: 
            for line in file:
                total_lines +=1
                for level in counts:
                    if level in line:
                        counts[level] +=1
                        destinations[level].write(line)
                        break 
else:
    print("Sorry, Read permission not allowed")


report ={
    "timestamp": datetime.now().isoformat(),
    "log_file": log_file,
    "total_lines": total_lines,
    "log_counts": counts
}


with open(output_file, "w") as file:
    json.dump(report, file, indent=4)
# print(report)

# help(os.makedirs)
# print(os.cpu_count())
# print(os.process_cpu_count())
# print(dir(os))
# if os.path.isdir(log_dir):
#     if os.access(log_dir,os.W_OK):
#         print("File has permission to Write ")
#     else:
#         print("File has not Write permission...")
#     print("Is directory...")
# else:
#     print("It is not directory")
 
# if os.path.isfile(log_file) and os.access(log_file, os.R_OK):
#     print(f"{log_file} is a file.")
# else:
#     print("File does not exist...")
# Check read/write permissions for the current directory
# if os.access('temp', os.R_OK):
#     print("Read permission granted for the current directory.")
# else:
#     print("Read permission denied for the current directory.")
    

# print("Current working directory:", os.getcwd())
# log_dir = os.path.join(os.getcwd(), "logs")
# # print("List of files and directories:", os.listdir('.'))
# # log_dir =  os.getcwd() + "/logs"

# os.makedirs("timestamp", exist_ok=True) 
# os.rmdir("timestamp")
# print("Log directory ready")

# # for name in os.listdir('.'):
# #     if os.path.isfile(name):
# #         print(f"{name} is a file.")
# #     elif os.path.isdir(name):
# #         print(f"{name} is a directory.")