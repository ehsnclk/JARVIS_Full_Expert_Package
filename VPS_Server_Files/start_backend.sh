#!/bin/bash
pkill -f dashboard_server.py || true
nohup python3 /home/ubuntu/dashboard_server.py > /home/ubuntu/dashboard.log 2>&1 &
echo 'Backend started.'
