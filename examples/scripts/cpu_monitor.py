import time
import psutil


def check_cpu_usage():
    while True:
        cpu_usage = psutil.cpu_percent(interval=1)
        print(f"CPU Utilization: {cpu_usage}%")
        if cpu_usage > 60:
            print("WARNING: High CPU utilization!")
        
        time.sleep(2)
        
        
check_cpu_usage()