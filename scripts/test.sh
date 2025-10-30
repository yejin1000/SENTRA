#!/bin/bash
set -e

echo "Running tests..."

cd backend
pytest tests/
cd ../dashboard
pytest tests/

echo "Tests completed."

