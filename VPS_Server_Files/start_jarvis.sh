#!/bin/bash
pkill -f dashboard_server.py
pkill -f cloudflared
sleep 2
nohup python3 /home/ubuntu/dashboard_server.py > /home/ubuntu/dashboard.log 2>&1 &
sleep 3
nohup cloudflared tunnel --url http://localhost:8080 > /home/ubuntu/cf_dashboard.log 2>&1 &
sleep 5
echo 'Systems started.'
