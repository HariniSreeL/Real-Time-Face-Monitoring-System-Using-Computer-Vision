"""CSV event logger for the face-monitoring prototype."""

import csv
from datetime import datetime
from pathlib import Path


class EventLogger:
    def __init__(self, log_dir):
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(parents=True, exist_ok=True)
        filename = datetime.now().strftime("session_%Y%m%d_%H%M%S.csv")
        self.path = self.log_dir / filename
        self.file = self.path.open("w", newline="", encoding="utf-8")
        self.writer = csv.writer(self.file)
        self.writer.writerow(["timestamp", "event", "face_count"])
        self.file.flush()

    def log(self, event, face_count):
        timestamp = datetime.now().isoformat(timespec="seconds")
        self.writer.writerow([timestamp, event, face_count])
        self.file.flush()
        print(f"[{timestamp}] {event} (faces={face_count})")

    def close(self):
        if not self.file.closed:
            self.file.close()
