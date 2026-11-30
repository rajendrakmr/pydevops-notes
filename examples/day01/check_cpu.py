import psutil

#check cpu threshold

def check_cpu_threshold():
    
    user_cpu= int(input("Enter the CPU threshold: "))
    
    print(user_cpu)
    
    current_cpu = psutil.cpu_percent(interval=1)
    print(f"Current CPU threshold: {current_cpu}%")
    if current_cpu > user_cpu:
        print("Email sent to high alert...")
    else:
        print("CPU  in safe state...")
        
        
check_cpu_threshold()