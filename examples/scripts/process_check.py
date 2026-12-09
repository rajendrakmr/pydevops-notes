import psutil

process_name ="nginx"
found =False

for process in psutil.process_iter(["pid","name"]): 
    try:
        if process.info["name"]==process_name:
            print(f"{process_name} is running")
            print(f"PID: {process.info['pid']}")
            found = True
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        pass
    
    
if not found:
    print(f"ALERT: {process_name} is not running!")