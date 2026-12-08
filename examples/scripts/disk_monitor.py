import psutil 

def disk_monitory(path): 
    disk = psutil.disk_usage(path)
    print(f"Total Disk: {disk.total / (1024**3):.2f} GB")
    print(f"Disk Used: {disk.used / (1024**3):.2f} GB")
    print(f"Disk Free: {disk.free / (1024**3):.2f} GB")
    print(f"Disk usage: {disk.percent} %")
    if disk.percent > 80:
        print("ALERT: Disk usage is above 80%!")


path = "/"
disk_monitory(path)