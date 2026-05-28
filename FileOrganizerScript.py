import os
import shutil
import logging

file_type ={
    'Images':['jpeg','jpg','tiff','gif','bmp','png','svg','heif','psd'],
    'Audio':['mp3','wav','aac','m4p','m4a'],
    'Video':['avi','wmv','mpeg','mpg','mp4'],
    'Documents':['doc','docx','pptx','pdf','epub','ppt','txt','xls','xlsx']
}

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("log.txt"),
        logging.StreamHandler()
    ]
)

def create_folder(path,folder_name):
    folder_path = os.path.join(path,folder_name)
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
        logging.info(f"Folder Created: {folder_name}")
    return folder_path

def get_dest_folder(extension):
    for folder, extensions in file_type.items():
        if extension in extensions:
            return folder
    return "Others"

def move_file(source,dest,dry_run):
    if dry_run:
        logging.info(f"Would move {source} to {dest}")
    else:
        shutil.move(source,dest)
        logging.info("File Moved!")

def handle_collision(folder_name,filename):
    dest_path = os.path.join(folder_name, filename)
    if not os.path.exists(dest_path):
        return dest_path
    
    name, ext = os.path.splitext(filename)
    counter = 1
    while True:
        new_filename = f"{name}_{counter}{ext}"
        new_dest_path = os.path.join(folder_name, new_filename)
        if not os.path.exists(new_dest_path):
            logging.warning(f"Collision! Renaming '{filename}' → '{new_filename}'")
            return new_dest_path
        counter += 1
    

def sub_folders(path,dry_run):
    logging.info(f"Started to organize the files : {path}")

    files = []
    for f in os.listdir(path):
        if os.path.isfile(os.path.join(path,f)):
            files.append(f)

    moves_file = 0
    skipped_file = 0

    for file in files:
        source = os.path.join(path,file)
        extension = file.split(".")[-1]

        folder_name = get_dest_folder(extension)
        dest = create_folder(path,folder_name)
        dest_path = handle_collision(dest,file)

        try:
            move_file(source,dest_path,dry_run)
            moves_file+=1
        except PermissionError:
            logging.warning(f"Permission denied : {file}")
            skipped_file+=1
        except Exception as e:
            logging.info(f"Error while moving file : {file} | {e}")
            skipped_file+=1
    logging.info(f"moved : {moves_file} files and skipped : {skipped_file} files")

path = input("Enter the file location : ")
if os.path.exists(path):
    user_choice = input("Do you want dry run (Yes/no) : ").lower()
    if user_choice == "yes":
        dry_run = True
        print("Dry run mode on. No files will be moved")
    elif user_choice == "no":
        dry_run = False
    sub_folders(path,dry_run)
else:
    print("Folder path doesn't exist")


