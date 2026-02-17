import csv
import random
from datetime import datetime, timedelta
import uuid
import os

OUT_PATH = "data/raw/app_events.csv"

os.makedirs("data/raw", exist_ok=True)

event_types = ["login", "logout", "click", "purchase"]
users = [f"users_{i}" for i in range(1,101)]

with open(OUT_PATH, "w", newline="") as f:
    writer = csv.writer(f)

    writer.writerow([
        "event_id",
        "user_id",
        "event_type",
        "timestamp"
    ])

    start = datetime.now()

    for _ in range(1000):
        writer.writerow([
            str(uuid.uuid4()),
            random.choice(users),
            random.choice(event_types),
            start + timedelta(seconds=random.randint(0,1000))
        ])

        print("App event data generated")