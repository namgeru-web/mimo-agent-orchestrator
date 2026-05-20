#!/bin/bash
# Monitoring script

echo "Monitoring system status..."

# Check API health
curl -s https://api.xiaomimimo.com/health || echo "MiMo API unreachable"

# Check running processes
ps aux | grep python | grep -v grep

echo "Monitoring complete."
