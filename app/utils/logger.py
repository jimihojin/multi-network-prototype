'''
from datetime import datetime

def log_event(message: str):
    with open("events.log", "a") as f:
        f.write(f"[{datetime.now()}] {message}\n")
'''

from pathlib import Path
from datetime import datetime

LOG_DIR = Path("app/data")
LOG_DIR.mkdir(parents=True, exist_ok=True)
LOG_FILE = LOG_DIR / "events.log"

def append_event(message: str) -> None:
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    with LOG_FILE.open("a", encoding="utf-8") as f:
        f.write(f"{datetime.now().isoformat(timespec='seconds')} {message}\n")

def get_events(limit: int = 200):
    if not LOG_FILE.exists():
        return []
    with LOG_FILE.open("r", encoding="utf-8") as f:
        lines = f.readlines()
    # 최근 이벤트가 위로 오도록 역순
    return list(reversed([line.strip() for line in lines][-limit:]))
