import os
import json
from collections import defaultdict
from datetime import datetime, timedelta, UTC

# Directory with JSON log files
log_dir = "logs"
ip_counts = defaultdict(int)

# Calculate the time one hour ago from now
now = datetime.now(UTC)
one_hour_ago = now - timedelta(hours=1)

print(f"\nShowing logs from the past hour (after {one_hour_ago.isoformat()}):")

# Loop through all files in the logs directory
for filename in os.listdir(log_dir):
    if filename.endswith(".json"):
        file_path = os.path.join(log_dir, filename)
        with open(file_path, "r") as f:
            logs = json.load(f)

        print(f"\nFile: {filename}")
        for log in logs:
            # Parse the timestamp string into a datetime object
            log_time = datetime.strptime(log["timestamp"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC)

            # Filter logs from the past hour
            ip = log["sourceIPAddress"]
            ip_counts[ip] += 1

            if log["level"] == "ERROR":
                print(f"{log['timestamp']} - {log['eventName']} from {ip}")

# print summary
print("\n Summary: IP Address Counts")
for ip, count in ip_counts.items():
    print(f"{ip}: {count} requests")