import os
parent_folder="examples"
for folder in os.listdir(parent_folder):
    path = os.path.join(parent_folder,folder)
    # if os.path.isdir(path)
    # print(path)

# for root, dirs, files in os.walk("."):
#     for file in files:
#         path = os.path.join(root, file)
#         print(path)
#         # if file.endswith(".md"):
#         #     print(os.path.join(root, file))