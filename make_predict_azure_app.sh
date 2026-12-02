#!/usr/bin/env bash

PORT=443
echo "Port: $PORT"

curl -d '{"features": [10]}' \
     -H "Content-Type: application/json" \
     -X POST https://mlops-flask-tammy-fudjezhkghg4gcb8.westus-01.azurewebsites.net/predict
echo ""

