#!/bin/bash

SOURCE="/home/ec2-user/cloud-monitoring/project-backups"
DESTINATION="s3://my-cloud-monitoring-project-2026-vn01/project-backups"

echo "===== DAILY S3 BACKUP ====="
echo "Backup started: $(date)"

aws s3 sync "$SOURCE/" "$DESTINATION/" --region ap-southeast-2

if [ $? -eq 0 ]; then
    echo "Backup status: SUCCESS"
else
    echo "Backup status: FAILED"
fi

echo "Backup completed: $(date)"
echo "==========================="
