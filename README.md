# File Organizer Script

Syntecxhub Internship - Week 2, Project 3

## About the Project
This is a simple Python script that scans a folder and moves files into different subfolders based on their file extensions. It helps keep your Desktop or Downloads folder clean automatically.

## Features
- Scans all files inside a given folder
- Moves files into subfolders by extension using `os` and `shutil`
- Handles same-name files by renaming them (`file_1.jpg`, `file_2.jpg`, etc.)
- Includes a dry-run mode to preview changes without moving files
- Saves a record of all moved files with date and time in `log.txt`
- Skips `organizer.py` and `log.txt` so they are not moved

## Folder Categories
- `Images` - `.jpg`, `.jpeg`, `.png`, `.gif`
- `Documents` - `.pdf`, `.txt`, `.docx`, `.pptx`, `.xlsx`
- `Videos` - `.mp4`, `.mkv`, `.avi`
- `Audio` - `.mp3`, `.wav`
- `Archives` - `.zip`, `.rar`
- `Code` - `.py`, `.java`, `.c`, `.cpp`, `.html`, `.css`, `.js`
- `Others` - all other file types

## Requirements
- Python 3
- No extra packages needed (uses built-in `os`, `shutil`, and `datetime` modules)

## How to Run
1. Open terminal or PowerShell in this folder.
2. Run the script:
   ```
   python organizer.py
   ```
3. Enter the path of the folder you want to organize (without quotes).
4. Choose dry-run mode:
   - Type `yes` to only see which files will move (no files are changed).
   - Type `no` to actually move the files.

## Logging
Whenever files are moved, the script creates a `log.txt` file inside the organized folder. Each line shows the date, time, old file name, and new file path.

## Optional: Scheduling
If you want to run this script automatically every day, replace the two `input()` lines in `organizer.py` with your fixed folder path and `dry_run = "no"`.

### Windows Task Scheduler
1. Open **Task Scheduler** and click **Create Basic Task**.
2. Set a name (for example, `File Organizer`) and choose **Daily**.
3. For Action, select **Start a program**.
4. Program/script: `python`
5. Add arguments: `organizer.py`
6. Start in: path to this folder.

### Linux / macOS (cron)
Run `crontab -e` in terminal and add this line to run it daily at 9:00 AM:
```
0 9 * * * python3 /path/to/organizer.py
```

## Files
- `organizer.py` - main Python script
- `README.md` - project information and usage steps
