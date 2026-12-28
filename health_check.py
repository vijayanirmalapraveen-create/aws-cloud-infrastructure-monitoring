import psutil
from datetime import datetime

print("===== EC2 SYSTEM HEALTH REPORT =====")
print("Date and Time:", datetime.now())

cpu = psutil.cpu_percent(interval=1)
memory = psutil.virtual_memory()
disk = psutil.disk_usage("/")

print("\nCPU Usage:", cpu, "%")
print("RAM Usage:", memory.percent, "%")
print("Available RAM:", round(memory.available / (1024**3), 2), "GB")
print("Disk Usage:", disk.percent, "%")
print("Free Disk Space:", round(disk.free / (1024**3), 2), "GB")

print("\n===== HEALTH STATUS =====")

if cpu > 80:
    print("WARNING: High CPU usage")
else:
    print("CPU: Normal")

if memory.percent > 80:
    print("WARNING: High RAM usage")
else:
    print("RAM: Normal")

if disk.percent > 80:
    print("WARNING: High disk usage")
else:
    print("Disk: Normal")

print("\n====================================")
