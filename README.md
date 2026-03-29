# VM AutoScale Demo

A simple Flask app to simulate CPU load for testing VM auto-scaling.

## Setup

```bash
pip install flask psutil
python app.py
```

## Endpoints

| Endpoint | Description |
|---|---|
| `GET /` | App status |
| `GET /health` | CPU and memory usage |
| `GET /stress/start` | Start CPU stress |
| `GET /stress/stop` | Stop CPU stress |

## Usage

```bash
# Check health
curl http://localhost:5000/health

# Start stress to trigger auto-scaling
curl http://localhost:5000/stress/start

# Stop stress
curl http://localhost:5000/stress/stop
```
