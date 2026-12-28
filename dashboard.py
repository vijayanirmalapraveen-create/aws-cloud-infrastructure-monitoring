import psutil
import subprocess
from datetime import datetime

print("\n========== AWS CLOUD MONITORING DASHBOARD ==========")
print("Time:", datetime.now())

cpu = psutil.cpu_percent(interval=1)
memory = psutil.virtual_memory()
disk = psutil.disk_usage("/")

nginx = subprocess.run(
    ["systemctl", "is-active", "nginx"],
    capture_output=True,
    text=True
).stdout.strip()

print("\nSYSTEM RESOURCES")
print("----------------")
print("CPU Usage:", cpu, "%")
print("RAM Usage:", memory.percent, "%")
print("Disk Usage:", disk.percent, "%")

print("\nWEB SERVER")
print("----------")
print("Nginx:", nginx)

try:
    import requests
    response = requests.get("http://localhost", timeout=5)
    print("Website HTTP Status:", response.status_code)
except Exception:
    print("Website: UNAVAILABLE")

print("\nHEALTH SUMMARY")
print("--------------")

if cpu > 80 or memory.percent > 80 or disk.percent > 80:
    print("WARNING: Resource threshold exceeded")
else:
    print("Resources: NORMAL")

if nginx != "active":
    print("WARNING: Nginx is not running")

print("\n=====================================================")
