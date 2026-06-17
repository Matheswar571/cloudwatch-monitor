#!/bin/bash
# ─────────────────────────────────────────────────────────
# deploy.sh — Run this on your EC2 instance after SSH login
# ─────────────────────────────────────────────────────────

set -e

echo "── Updating system packages ──"
sudo apt update -y && sudo apt upgrade -y

echo "── Installing Python & pip ──"
sudo apt install -y python3 python3-pip git

echo "── Cloning your repository ──"
# Replace with your actual GitHub repo URL
git clone https://github.com/YOUR_USERNAME/cloudwatch-monitor.git
cd cloudwatch-monitor

echo "── Installing Python dependencies ──"
pip3 install -r requirements.txt --break-system-packages

echo "── Installing & configuring systemd service ──"
sudo tee /etc/systemd/system/dashboard.service > /dev/null <<EOF
[Unit]
Description=System Metrics Dashboard
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/cloudwatch-monitor
ExecStart=/usr/bin/python3 app.py
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
EOF

sudo systemctl daemon-reload
sudo systemctl enable dashboard
sudo systemctl start dashboard

echo ""
echo "✅ Deployment complete!"
echo "   App is running on port 5000"
echo "   Check status: sudo systemctl status dashboard"
