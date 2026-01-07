import subprocess
from datetime import datetime
import os
import re

TARGET = "192.168.8.1"
RESULTS_DIR = "results"
LOG_FILE = f"{RESULTS_DIR}/security_alerts.log"

os.makedirs(RESULTS_DIR, exist_ok=True)

today = datetime.now().strftime("%Y-%m-%d")

today_file = f"{RESULTS_DIR}/scan_{today}.txt"

# -------------------------
# Run Nmap with service detection
# -------------------------
command = ["nmap", "-sV", TARGET]
result = subprocess.run(command, capture_output=True, text=True)

# Save today's scan
with open(today_file, "w") as file:
    file.write(result.stdout)

# -------------------------
# Extract services
# -------------------------
def extract_services(text):
    services = {}
    pattern = r"(\d+)/tcp\s+open\s+(\S+)\s*(.*)"

    for line in text.splitlines():
        match = re.search(pattern, line)
        if match:
            port = match.group(1)
            service = match.group(2)
            version = match.group(3).strip()
            services[port] = f"{service} {version}"

    return services

today_services = extract_services(result.stdout)

# -------------------------
# Find latest previous scan
# -------------------------
previous_scans = sorted(
    f for f in os.listdir(RESULTS_DIR)
    if f.startswith("scan_") and f.endswith(".txt") and f != f"scan_{today}.txt"
)

if not previous_scans:
    print("ℹ No previous scan to compare (first run)")
    exit()

latest_scan = previous_scans[-1]

with open(os.path.join(RESULTS_DIR, latest_scan)) as file:
    yesterday_services = extract_services(file.read())

# -------------------------
# Compare services
# -------------------------
alerts = []

# New ports
for port in today_services:
    if port not in yesterday_services:
        alerts.append(
            f"New port {port}/tcp running {today_services[port]}"
        )

# Changed services
for port in today_services:
    if port in yesterday_services:
        if today_services[port] != yesterday_services[port]:
            alerts.append(
                f"Service change on port {port}: "
                f"{yesterday_services[port]} → {today_services[port]}"
            )

# -------------------------
# Alert handling
# -------------------------
if alerts:
    with open(LOG_FILE, "a") as log:
        for alert in alerts:
            message = f"[{datetime.now()}] ALERT on {TARGET}: {alert}\n"
            print(message.strip())
            log.write(message)
else:
    print(" No service changes detected")
