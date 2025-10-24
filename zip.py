import os
from zipfile import ZipFile

# Read excluded folders from file
exclude_file = 'exclude.txt'
excluded_folders = set()
if os.path.isfile(exclude_file):
    with open(exclude_file, 'r') as f:
        for line in f:
            folder = line.strip()
            if folder:
                excluded_folders.add(os.path.normpath(folder))

folder_path = input("Enter the path to the folder you want to zip: ").strip()

if not os.path.isdir(folder_path):
    print("The specified path is not a valid folder.")
else:
    zip_filename = os.path.basename(folder_path.rstrip("/\\")) + ".zip"
    with ZipFile(zip_filename, 'w') as zipf:
        for root, dirs, files in os.walk(folder_path):
            # Remove excluded folders from traversal
            dirs[:] = [d for d in dirs if os.path.relpath(os.path.join(root, d), folder_path) not in excluded_folders]
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, folder_path)
                zipf.write(file_path, arcname=arcname)
    print(f"All files in '{folder_path}' (excluding folders from '{exclude_file}') zipped into '{zip_filename}'")