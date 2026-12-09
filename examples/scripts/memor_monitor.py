import psutil
from utilities import human_readable
def memory_monitory():
    memory = psutil.virtual_memory()
    
    print(f"Total RAM: {human_readable(memory.total)}")
    print(f"Used RAM:{human_readable(memory.used)}")
    print(f"Available RAM:{human_readable(memory.available)}")
    print(f"Memory Usages:{memory.percent}%")
    
    if memory.percent > 60:
        print("ALERT: High memory utilization!") 
    
    
memory_monitory()