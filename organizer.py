import os
import shutil
import datetime

folder = input("Enter folder path: ").strip().strip('"')
dry_run = input("Dry run mode? (yes/no): ").lower()

files = os.listdir(folder)

for file in files:
    old_path = os.path.join(folder, file)

    if os.path.isfile(old_path):
        if file == "organizer.py" or file == "log.txt":
            continue

        name, ext = os.path.splitext(file)
        ext = ext.lower()

        if ext in [".jpg", ".jpeg", ".png", ".gif"]:
            category = "Images"
        elif ext in [".pdf", ".txt", ".docx", ".pptx", ".xlsx"]:
            category = "Documents"
        elif ext in [".mp4", ".mkv", ".avi"]:
            category = "Videos"
        elif ext in [".mp3", ".wav"]:
            category = "Audio"
        elif ext in [".zip", ".rar"]:
            category = "Archives"
        elif ext in [".py", ".java", ".c", ".cpp", ".html", ".css", ".js"]:
            category = "Code"
        else:
            category = "Others"

        new_folder = os.path.join(folder, category)
        new_path = os.path.join(new_folder, file)

        count = 1
        while os.path.exists(new_path):
            new_name = name + "_" + str(count) + ext
            new_path = os.path.join(new_folder, new_name)
            count = count + 1

        if dry_run == "yes" or dry_run == "y":
            print("Will move:", file, "to", new_path)
        else:
            if not os.path.exists(new_folder):
                os.mkdir(new_folder)

            shutil.move(old_path, new_path)
            print("Moved:", file, "to", new_path)

            log = open(os.path.join(folder, "log.txt"), "a")
            time_now = str(datetime.datetime.now())
            log.write(time_now + " - Moved " + file + " to " + new_path + "\n")
            log.close()

print("Done!")
