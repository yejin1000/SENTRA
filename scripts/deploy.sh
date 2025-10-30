#!/bin/bash
set -e

echo "Deploying AI SOT Platform..."

if [ ! -f .env ]; then
  echo "Missing .env file. Please copy .env.example to .env and update values."
  exit 1
fi

docker-compose up --build -d
echo "Deployment complete. Backend on http://localhost:8000, Dashboard on http://localhost:8501"
