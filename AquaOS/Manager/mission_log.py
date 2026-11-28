from pathlib import Path
from datetime import datetime

LOG_FILE = Path(__file__).resolve().parents[2] / "mission.log"

def log_event(message):
    timestamp = datetime.now()

    with open(LOG_FILE, "a") as file:
        file.write(f"{timestamp} - {message}\n")

    print("Mission Event Logged!")