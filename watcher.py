import os
import time
import logging
import shutil
from datetime import datetime

def backup_file(src_path):
    """
    Copies the modified file to backup_snapshots folder with a timestamp.
    """
    backup_dir = os.path.join(os.getcwd(), "backup_snapshots")
    os.makedirs(backup_dir, exist_ok=True)

    base_name = os.path.basename(src_path)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_name = f"{timestamp}_{base_name}"
    backup_path = os.path.join(backup_dir, backup_name)

    shutil.copy2(src_path, backup_path)  # copy2 preserves metadata
    logging.info(f"[BACKUP] {src_path} -> {backup_path}")

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(message)s")

class FileEventHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory:
            logging.info(f"[CREATED] {event.src_path}")
            backup_file(event.src_path)  # optional: backup on creation too

    def on_modified(self, event):
        if not event.is_directory:
            logging.info(f"[MODIFIED] {event.src_path}")
            backup_file(event.src_path)  # backup on modification

    def on_deleted(self, event):
        if not event.is_directory:
            logging.info(f"[DELETED] {event.src_path}")


if __name__ == "__main__":
    path = os.path.join(os.getcwd(), "test_folder")
    os.makedirs(path, exist_ok=True)

    handler = FileEventHandler()
    observer = Observer()
    observer.schedule(handler, path, recursive=True)
    observer.start()

    print(f"👀 Watching folder: {path} (Press Ctrl+C to stop)")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()
