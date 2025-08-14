from __future__ import annotations
import os
import csv
from datetime import datetime
from typing import List, Dict, Optional

def get_logger(name: str) -> CSVLogger:
    return CSVLogger("data/logs/conversations.csv")

class CSVLogger:
    def __init__(self, csv_path: str):
        self.csv_path = csv_path
        os.makedirs(os.path.dirname(csv_path), exist_ok=True)
        if not os.path.exists(csv_path):
            self._write_header()

    def _write_header(self):
        with open(self.csv_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["timestamp", "user", "assistant"])

    def append(self, user_text: str, assistant_text: str) -> None:
        with open(self.csv_path, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([
                datetime.now().isoformat(timespec="seconds"),
                user_text,
                assistant_text
            ])

    def read_all(self) -> List[Dict[str, str]]:
        if not os.path.exists(self.csv_path):
            return []
            
        with open(self.csv_path, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            return list(reader)

    def clear(self) -> None:
        self._write_header()