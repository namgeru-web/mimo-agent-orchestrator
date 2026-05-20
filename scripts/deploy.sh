#!/bin/bash
# Deployment script

echo "Deploying Multi-Modal AI Agent Orchestration System..."

# Install dependencies
pip install -r requirements.txt

# Run tests
python -m pytest tests/

echo "Deployment complete!"
