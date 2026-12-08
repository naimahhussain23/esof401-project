# ESOF401 Final Project: From Code to Production

**Student:** Naimah Naimah (20232022182)
**Course:** Software Deployment and Maintenance (ESOF401)
**Repository:** https://github.com/naimahhussain23/esof401-project

## Overview
A lightweight Python Flask To-Do REST API packaged with Docker, tested and built automatically via GitHub Actions, and monitored using Prometheus and Grafana.

## Endpoints
- GET /health - Health check (200 OK)
- GET /todos - List all to-do items
- POST /todos - Create a to-do item ({"task": "..."})
- GET /slow?seconds=2 - Simulated slow response
- GET /error - Simulated 500 error and structured JSON log
- GET /metrics - Prometheus metrics endpoint

## How to Run Locally
1. Clone: git clone https://github.com/naimahhussain23/esof401-project.git
2. Enter folder: cd esof401-project
3. Start stack: docker compose up --build -d
4. App: http://localhost:5000/health | Prometheus: http://localhost:9090 | Grafana: http://localhost:3000 (admin / admin)

## How to Run Tests
pip install -r app/requirements.txt && PYTHONPATH=. pytest -v
