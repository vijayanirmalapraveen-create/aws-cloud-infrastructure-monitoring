import psutil
from datetime import datetime

cpu = psutil.cpu_percent(interval=1)
memory = psutil.virtual_memory()
disk = psutil.disk_usage("/")

print("===== SYSTEM ALERT MONITOR =====")
print("Time:", datetime.now())

alerts = []

if cpu > 80:
    alerts.append("HIGH CPU USAGE")

if memory.percent > 80:
    alerts.append("HIGH RAM USAGE")

if disk.percent > 80:
    alerts.append("HIGH DISK USAGE")

if alerts:
    print("ALERTS DETECTED:")
    for alert in alerts:
        print("WARNING:", alert)
else:
    print("System Status: HEALTHY")

print("CPU:", cpu, "%")
print("RAM:", memory.percent, "%")
print("Disk:", disk.percent, "%")
print("================================")
