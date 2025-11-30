import os
import shutil

def file_organizer(folder_path):
    file_types = {
        "Images": [".jpg", ".jpeg", ".png", ".gif", ".JPG", ".JPEG", ".PNG", ".GIF"],
        "Documents": [".pdf", ".docx", ".txt", ".pptx", ".xlsx", ".PDF", ".DOCX", ".TXT", ".PPTX", ".XLSX"],
        "Videos": [".mp4", ".mkv", ".mov", ".MP4", ".MKV", ".MOV"],
        "Audio": [".mp3", ".wav", ".MP3", ".WAV"],
        "Compressed": [".zip", ".rar", ".7z", ".ZIP", ".RAR", ".7Z"],
        "Applications": [".exe", ".msi", ".EXE", ".MSI"],
    }

    try:
        folder_dir = os.listdir(folder_path)
    except FileNotFoundError as e:
        print("Given Folder is not Found!")
        return
    
    for file in folder_dir:
        file_path = os.path.join(folder_path, file)
        
        if os.path.isdir(file_path):
            continue
        
        for file_type in file_types:
            for i in range(len(file_types[file_type])):
                if file.endswith(file_types[file_type][i]):
                    destination_path = os.path.join(folder_path, file_type)
                
                    if os.path.isdir(destination_path) == False:
                        os.makedirs(destination_path, exist_ok=True)
                    
                    shutil.move(file_path, destination_path)
                
                    print(f"Moved: {file} --> {destination_path}")

                    

print(" ==== File Organizer ==== ")
folder_path = input("Enter Folder Path :")

file_organizer(folder_path)

print(" === Organized Folder === ")
folder_dir = os.listdir(folder_path)

for dir in folder_dir:
    print(dir)
