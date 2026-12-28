import platform
import os
from datetime import datetime

print("AWS EC2 SYSTEM INFORMATION")
print("--------------------------")

print("Operating System:", platform.system())
print("OS Version:", platform.release())
print("CPU Cores:", os.cpu_count())
print("Current Time:", datetime.now())
