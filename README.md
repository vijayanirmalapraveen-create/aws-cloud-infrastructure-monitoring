# AWS Cloud Infrastructure Monitoring & Alerting System

## Project Overview
A Python-based cloud infrastructure monitoring project deployed on an Amazon EC2 instance. It monitors system resources, checks Nginx server health, generates reports and backs up monitoring data to Amazon S3.

## Technologies Used
- AWS EC2
- Amazon S3
- IAM Roles
- Amazon Linux 2023
- Python
- Linux
- Nginx
- AWS CLI
- Git and GitHub
- Cron

## Key Features
- CPU, RAM and disk usage monitoring.
- Automated monitoring using Cron.
- Nginx server health monitoring.
- Monitoring logs and system reports.
- S3-based backup of monitoring files.
- Health checks and alert monitoring scripts.
- Git-based source code management.

## Project Structure
- monitor.py - System resource monitoring.
- full_monitor.py - Combined system monitoring.
- nginx_monitor.py - Nginx health monitoring.
- health_check.py - Server health checks.
- alert_monitor.py - Alert monitoring.
- dashboard.py - Monitoring dashboard.
- backup_to_s3.sh - S3 backup script.

## Deployment
The monitoring scripts run on an Amazon Linux 2023 EC2 instance. AWS CLI and an EC2 IAM role are used for secure S3 access.

## Project Screenshots

### EC2 Infrastructure Monitoring
![EC2 Monitoring Output](screenshots/ec2-monitoring-output.png)

### Amazon S3 Backup Storage
![S3 Backup Storage](screenshots/s3-backup-storage.png)

## Architecture
See [ARCHITECTURE.md](ARCHITECTURE.md) for the project architecture diagram.

## Author
Vijaya Nirmala D P
GitHub: https://github.com/vijayanirmalapraveen-create
