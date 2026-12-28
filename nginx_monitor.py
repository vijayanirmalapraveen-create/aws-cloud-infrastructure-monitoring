import subprocess
from datetime import datetime

print("===== NGINX SERVER MONITOR =====")
print("Time:", datetime.now())

# Check Nginx service
result = subprocess.run(
    ["systemctl", "is-active", "nginx"],
    capture_output=True,
    text=True
)

status = result.stdout.strip()

print("\nNginx Status:", status)

# Read access log
log_file = "/var/log/nginx/access.log"

try:
    with open(log_file, "r") as file:
        logs = file.readlines()

    success = sum('" 200 ' in line for line in logs)
    client_errors = sum('" 4' in line for line in logs)
    server_errors = sum('" 5' in line for line in logs)

    print("Successful Requests:", success)
    print("Client Errors:", client_errors)
    print("Server Errors:", server_errors)

except PermissionError:
    print("Permission denied while reading Nginx logs.")

print("\n================================")
