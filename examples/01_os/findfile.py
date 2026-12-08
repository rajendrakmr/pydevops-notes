import os
import shutil

BASE_PATH = "/home/rajendra/kind-cluster/pydevops-notes"
LIMIT = 4 * 1024 * 1024  # 15 MB

def get_folder_size(folder):
    total_size =0
    for root,dir,files in os.walk(folder):
         for file in files:
            file_path = os.path.join(root, file)
            try:
                total_size += os.path.getsize(file_path)
            except OSError:
                pass 
    return total_size

def delete_large_size_items():
    for root,dirs,files in os.walk(BASE_PATH,topdown=True):
        
                
        for file in files:
            file_path= os.path.join(root,file)
            try:
                file_size=os.path.getsize(file_path)
                if file_size > LIMIT:
                    print(file_path)
                    # os.remove(file_path)
            except OSError as e:
                print(f"Error: {e}")
                
        for directory in dirs:
                    dir_path=os.path.join(root,directory)
                    try:
                        dir_size = get_folder_size(dir_path)
                        if dir_size > LIMIT:
                            shutil.rmtree(dir_path)
                            shutil.
                            print(dir_path)
                    except OSError as e:
                        print(f"Error: {e}")
 
    
    
delete_large_size_items()