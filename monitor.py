import psutil
import platform
from datetime import datetime

print("\n===== AWS EC2 SYSTEM MONITOR =====")

print("Time:", datetime.now())
print("Operating System:", platform.system())

# CPU monitoring
cpu = psutil.cpu_percent(interval=1)
print("CPU Usage:", cpu, "%")

# Memory monitoring
memory = psutil.virtual_memory()
print("RAM Usage:", memory.percent, "%")
print("Available RAM:", round(memory.available / (1024 ** 3), 2), "GB")

# Disk monitoring
disk = psutil.disk_usage("/")
print("Disk Usage:", disk.percent, "%")
print("Free Disk Space:", round(disk.free / (1024 ** 3), 2), "GB")

print("==================================")
