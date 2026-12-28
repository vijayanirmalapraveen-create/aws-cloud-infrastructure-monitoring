# AWS Cloud Infrastructure Monitoring Architecture

## Architecture Diagram

```mermaid
flowchart TD
    A[Amazon EC2 Instance<br/>Amazon Linux 2023]
    B[Cron Scheduler<br/>Every 5 Minutes]
    C[Python Monitoring Scripts]
    D[CPU, RAM and Disk Metrics]
    E[Nginx Health Checks]
    F[Monitoring Logs and Reports]
    G[Backup Script]
    H[Amazon S3 Bucket]
    I[EC2 IAM Role]
    J[GitHub Repository]

    A --> B
    B --> C
    C --> D
    C --> E
    D --> F
    E --> F
    F --> G
    G --> H
    I -. Secure S3 permissions .-> G
    C -. Source code and documentation .-> J
