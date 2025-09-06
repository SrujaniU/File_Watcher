import os
import time
import logging
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(message)s")

class FileEventHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory:
            logging.info(f"[CREATED] {event.src_path}")

    def on_modified(self, event):
        if not event.is_directory:
            logging.info(f"[MODIFIED] {event.src_path}")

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
