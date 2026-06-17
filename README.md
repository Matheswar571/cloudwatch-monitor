# System Metrics Dashboard — AWS EC2 + CloudWatch

A real-time system monitoring dashboard built with Python Flask, deployed on AWS EC2, and integrated with AWS CloudWatch for alerting and observability.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Flask](https://img.shields.io/badge/Flask-3.0-green)
![AWS](https://img.shields.io/badge/AWS-EC2%20%7C%20CloudWatch%20%7C%20SNS-orange)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

---

## Features

- Live CPU, Memory, Disk, and Network metrics (refreshes every 3 seconds)
- Real-time line chart showing last 30 readings
- In-browser alerts when CPU > 80% or Memory > 85%
- AWS CloudWatch alarms with SNS email notifications
- CloudWatch Dashboard for centralized monitoring
- Runs as a systemd service (auto-restarts on failure)

---

## Architecture

```
User Browser
     │
     ▼
EC2 Instance (Ubuntu)
  └── Flask App (port 5000)
        ├── /            → Dashboard UI
        ├── /api/metrics → Live JSON metrics
        └── /health      → Health check endpoint
              │
              ▼
        AWS CloudWatch
          ├── CPU Alarm    → SNS → Email Alert
          ├── Network Alarm→ SNS → Email Alert
          └── Dashboard    → Visual monitoring
```

---

## Tech Stack

| Layer | Technology |
|---|---|
| Application | Python 3, Flask |
| Metrics Collection | psutil |
| Frontend | HTML, CSS, Chart.js |
| Cloud | AWS EC2 (Ubuntu), Security Groups |
| Monitoring | AWS CloudWatch, SNS |
| IaC | AWS CLI, boto3 |
| Process Manager | systemd |

---

## Deployment Steps

### 1. Launch EC2 Instance
- AMI: Ubuntu 22.04 LTS
- Instance type: t2.micro (free tier)
- Security Group: open port 22 (SSH) and 5000 (app)

### 2. SSH into EC2 and deploy
```bash
ssh -i your-key.pem ubuntu@your-ec2-public-ip
git clone https://github.com/YOUR_USERNAME/cloudwatch-monitor.git
cd cloudwatch-monitor
chmod +x deploy.sh
./deploy.sh
```

### 3. Access the dashboard
```
http://your-ec2-public-ip:5000
```

### 4. Set up CloudWatch alarms
```bash
# Edit cloudwatch_setup.py — add your EC2 Instance ID and email
python3 cloudwatch_setup.py
```

---

## CloudWatch Alarms

| Alarm | Condition | Action |
|---|---|---|
| HighCPU | CPU > 80% for 2 min | SNS Email |
| HighNetworkIn | Network > 50 MB in 5 min | SNS Email |

---

## Project Structure

```
cloudwatch-monitor/
├── app.py                 # Flask application
├── cloudwatch_setup.py    # CloudWatch alarms & dashboard
├── deploy.sh              # EC2 deployment script
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html         # Dashboard UI
└── README.md
```

---

## Author
Matheswar V — [LinkedIn](https://www.linkedin.com/in/matheswar-v-058121296/)
