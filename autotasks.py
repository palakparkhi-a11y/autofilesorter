"""
Auto File Sorter
================
Watches a folder (default: ~/Downloads) and automatically moves files
into categorized subfolders based on file type.

Usage:
    python auto_file_sorter.py                    # Watch ~/Downloads
    python auto_file_sorter.py /path/to/folder    # Watch a custom folder
    python auto_file_sorter.py --sort-once        # Sort once and exit (no watching)
"""

import os
import sys
import time
import shutil
import logging
import argparse
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler


# FILE TYPE → SUBFOLDER MAPPING

FILE_CATEGORIES = {
    "Images":     [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".ico", ".tiff"],
    "Videos":     [".mp4", ".mkv", ".mov", ".avi", ".wmv", ".flv", ".webm", ".m4v"],
    "Audio":      [".mp3", ".wav", ".aac", ".flac", ".ogg", ".wma", ".m4a"],
    "Documents":  [".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt", ".odt", ".ods"],
    "Archives":   [".zip", ".tar", ".gz", ".rar", ".7z", ".bz2", ".xz"],
    "Code":       [".py", ".js", ".ts", ".html", ".css", ".java", ".c", ".cpp", ".go", ".rs", ".sh", ".json", ".xml", ".yaml", ".yml"],
    "Executables":[".exe", ".msi", ".dmg", ".pkg", ".deb", ".rpm", ".appimage"],
}


# LOGGING SETUP

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(message)s", 
    datefmt="%Y-%m-%d %H:%M:%S", 
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler("file_sorter.log", encoding="utf-8"),#log file will be created in the current working directory
    ],
)
log = logging.getLogger(__name__)



# HELPER FUNCTIONS

def get_category(file_path: Path) -> str: #get_category function takes a file path as input and returns the category folder name based on the file's extension.
    # If the extension does not match any predefined categories, it returns 'Others'.
    """Return the category folder name for a given file, or 'Others'."""
    ext = file_path.suffix.lower() # Get the file extension in lowercase
    for category, extensions in FILE_CATEGORIES.items():
        if ext in extensions:
            return category
    return "Others"


def safe_move(src: Path, dest_dir: Path) -> None: #safe_move function moves a file from the source path to the destination directory. 
    #If a file with the same name already exists in the destination, it appends a counter to the filename to avoid overwriting.
    """Move src to dest_dir, renaming if a file with the same name already exists."""
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / src.name #dest is the destination path, constructed by combining the destination directory and the source file's name.

    # If a file with that name exists, append a counter
    if dest.exists():
        stem, suffix = src.stem, src.suffix
        counter = 1
        while dest.exists():
            dest = dest_dir / f"{stem}_{counter}{suffix}"
            counter += 1

    shutil.move(str(src), str(dest))
    log.info(f"Moved  '{src.name}'  →  {dest_dir.name}/")


def sort_folder(watch_dir: Path) -> dict:
    """Sort all existing files in watch_dir into subfolders. Returns a stats dict."""
    stats = {"moved": 0, "skipped": 0, "errors": 0}

    for item in watch_dir.iterdir():
        # Skip directories, hidden files, and the log file itself
        if item.is_dir() or item.name.startswith(".") or item.name == "file_sorter.log":
            stats["skipped"] += 1
            continue
        try:
            category = get_category(item)
            safe_move(item, watch_dir / category)
            stats["moved"] += 1
        except Exception as e:
            log.error(f"Error moving '{item.name}': {e}")
            stats["errors"] += 1

    return stats



# WATCHDOG EVENT HANDLER

class FileSortHandler(FileSystemEventHandler):#It categorizes and moves the files into appropriate subfolders based on their extensions.
    """Reacts to new files dropped into the watched folder."""

    def __init__(self, watch_dir: Path):#watch_dir is the directory that the handler will monitor for new files. 
        self.watch_dir = watch_dir

    def on_created(self, event):#on_created method is called whenever a new file is created in the watched directory. It checks if the new file is valid for processing, determines its category, and moves it to the appropriate subfolder.
        if event.is_directory:
            return

        file_path = Path(event.src_path)

        # Ignore hidden files and already-categorized files (inside subfolders)
        if file_path.name.startswith("."):
            return
        if file_path.parent != self.watch_dir:
            return  # file is already inside a subfolder

        # Small delay to ensure the file has finished being written
        time.sleep(1)

        try:
            category = get_category(file_path)
            safe_move(file_path, self.watch_dir / category)
        except Exception as e:
            log.error(f"Error handling new file '{file_path.name}': {e}")



# MAIN

def main():
    parser = argparse.ArgumentParser(description="Auto File Sorter")#argparse.ArgumentParser is used to create a command-line interface for the script, allowing users to specify the folder to watch and whether to sort existing files once without watching for new files.
    parser.add_argument(
        "folder",
        nargs="?",#nargs="?" means that the folder argument is optional. If not provided, it defaults to the user's Downloads directory.
        default=str(Path.home() / "Downloads"),
        help="Folder to watch/sort (default: ~/Downloads)",
    )
    parser.add_argument( #to exit without watching for new files after sorting exisiting files.
        "--sort-once",
        action="store_true",
        help="Sort existing files once and exit without watching",
    )
    args = parser.parse_args()#parses the command-line arguments and stores them in the args variable for later use.

    watch_dir = Path(args.folder).expanduser().resolve()

    if not watch_dir.exists():
        log.error(f"Folder not found: {watch_dir}")
        sys.exit(1)

    log.info(f"📁 Target folder : {watch_dir}")

    # ── Sort existing files first ──
    log.info("Sorting existing files...")
    stats = sort_folder(watch_dir)
    log.info(
        f"Done — moved: {stats['moved']}, skipped: {stats['skipped']}, errors: {stats['errors']}"
    )

    if args.sort_once:
        log.info("--sort-once flag set. Exiting.")
        return

    # ── Start watching for new files ──
    event_handler = FileSortHandler(watch_dir)
    observer = Observer()
    observer.schedule(event_handler, str(watch_dir), recursive=False)
    observer.start()

    log.info("👀 Watching for new files... Press Ctrl+C to stop.\n")

    try:
        while True:
            time.sleep(2)
    except KeyboardInterrupt:
        log.info("Stopping watcher...")
        observer.stop()

    observer.join()
    log.info("File sorter stopped.")


if __name__ == "__main__":
    main()