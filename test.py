import os
import shutil

# folders
source_folder = r"ima"
destination_folder = r"des"

# make destination folder
os.makedirs(destination_folder, exist_ok=True)


moved_count = 0

# Loop files and move .jpg files
for file_name in os.listdir(source_folder):
    file_path = os.path.join(source_folder, file_name)
    

    if not os.path.isfile(file_path):
        continue
    
    if file_name.lower().endswith(".jpg"):
        destination_path = os.path.join(destination_folder, file_name)
        
        try:
            shutil.move(file_path, destination_path)
            print(f"Moved: {file_name}")
            moved_count += 1
        except Exception as e:
            print(f"Error moving {file_name}: {e}")

print(f"\nAll done! {moved_count} JPG file(s) moved successfully.")