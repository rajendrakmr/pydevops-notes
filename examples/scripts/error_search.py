file_path = "/home/rajendra/kind-cluster/pydevops-notes/examples/scripts/apache_2k.log"

with open(file_path, "r", errors="ignore") as file:
   for line_number, line in enumerate(file, start=1):
        if "error" in line:
            print(f"Line {line_number}: {line.strip()}")