import os
import stat
from datetime import datetime
 
for item in os.listdir("."):
    info = os.stat(item)
    permissions = stat.filemode(info.st_mode)
    size = info.st_size
    modified = datetime.fromtimestamp(info.st_mtime)

    print(permissions, size, modified, item)
    
    
with os.scandir(".") as entries:
    for entry in entries:
        info = entry.stat()

        print(
            stat.filemode(info.st_mode),
            info.st_size,
            entry.name
        )
 
# print(os.listdir())
# os.chmod("info.log",0o750)