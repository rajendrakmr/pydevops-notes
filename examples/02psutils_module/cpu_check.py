import psutil

for process in psutil.process_iter(["pid", "name", "cpu_percent", "memory_percent"]):
    try:
        print(process.info)
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        pass