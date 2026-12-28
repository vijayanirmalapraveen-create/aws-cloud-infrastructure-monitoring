import psutil
import subprocess
import requests
from datetime import datetime

print("\n===== AWS EC2 FULL MONITORING =====")
print("Time:", datetime.now())

# CPU monitoring
cpu = psutil.cpu_percent(interval=1)
print("\nCPU Usage:", cpu, "%")

# RAM monitoring
memory = psutil.virtual_memory()
print("RAM Usage:", memory.percent, "%")

# Disk monitoring
disk = psutil.disk_usage("/")
print("Disk Usage:", disk.percent, "%")

# Nginx service monitoring
nginx = subprocess.run(
    ["systemctl", "is-active", "nginx"],
    capture_output=True,
    text=True
)
print("Nginx Status:", nginx.stdout.strip())

# Website availability
try:
    response = requests.get("http://localhost", timeout=5)
    print("Website HTTP Status:", response.status_code)
except requests.RequestException:
    print("Website Status: UNAVAILABLE")

print("\n===================================")
