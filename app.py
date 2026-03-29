from flask import Flask, jsonify
import threading, math, os, psutil

app = Flask(__name__)
stress_running = False

def cpu_worker():
    while stress_running:
        [math.sqrt(i) for i in range(1000000)]

@app.route("/")
def home():
    return jsonify({"status": "running", "app": "VM AutoScale Demo"})

@app.route("/health")
def health():
    cpu = psutil.cpu_percent(interval=1)
    mem = psutil.virtual_memory()
    return jsonify({
        "cpu_percent": cpu,
        "memory_percent": mem.percent,
        "healthy": cpu < 90
    })

@app.route("/stress/start")
def start_stress():
    global stress_running
    stress_running = True
    for _ in range(os.cpu_count()):
        t = threading.Thread(target=cpu_worker, daemon=True)
        t.start()
    return jsonify({"status": "stress_started"})

@app.route("/stress/stop")
def stop_stress():
    global stress_running
    stress_running = False
    return jsonify({"status": "stress_stopped"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
