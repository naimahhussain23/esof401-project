import json
import logging
import os
import time
from datetime import datetime, timezone
from flask import Flask, jsonify, request, Response
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

STUDENT_TAG = os.getenv("STUDENT_TAG", "Naimah_ESOF401")

class JsonFormatter(logging.Formatter):
    def format(self, record):
        payload = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname.lower(),
            "student": STUDENT_TAG,
            "message": record.getMessage(),
        }
        return json.dumps(payload)

logger = logging.getLogger("todo_app")
logger.setLevel(logging.INFO)
handler = logging.StreamHandler()
handler.setFormatter(JsonFormatter())
logger.handlers = [handler]

app = Flask(__name__)

REQUEST_COUNT = Counter(
    "app_http_requests_total",
    "Total HTTP requests",
    ["method", "endpoint", "status"],
)
REQUEST_LATENCY = Histogram(
    "app_http_request_duration_seconds",
    "HTTP request latency in seconds",
    ["endpoint"],
)

todos = [
    {"id": 1, "task": "Finish ESOF401 observability setup", "done": False}
]

@app.before_request
def start_timer():
    request.start_time = time.time()

@app.after_request
def record_metrics(response):
    duration = time.time() - getattr(request, "start_time", time.time())
    endpoint = request.path
    REQUEST_COUNT.labels(
        method=request.method,
        endpoint=endpoint,
        status=str(response.status_code),
    ).inc()
    REQUEST_LATENCY.labels(endpoint=endpoint).observe(duration)
    return response

@app.route("/health", methods=["GET"])
def health():
    logger.info(f"Health check called ({STUDENT_TAG})")
    return jsonify({"status": "ok", "student": STUDENT_TAG}), 200

@app.route("/todos", methods=["GET"])
def get_todos():
    logger.info(f"Fetched {len(todos)} todos")
    return jsonify(todos), 200

@app.route("/todos", methods=["POST"])
def create_todo():
    data = request.get_json(silent=True) or {}
    task = data.get("task")
    if not task:
        logger.warning("Attempted to create a todo without a 'task' field")
        return jsonify({"error": "Field 'task' is required"}), 400
    new_item = {"id": len(todos) + 1, "task": task, "done": False}
    todos.append(new_item)
    logger.info(f"Created todo id={new_item['id']}")
    return jsonify(new_item), 201

@app.route("/slow", methods=["GET"])
def slow_endpoint():
    delay = float(request.args.get("seconds", 1.5))
    time.sleep(delay)
    logger.warning(f"Slow endpoint completed after {delay}s")
    return jsonify({"message": f"Slept for {delay}s"}), 200

@app.route("/error", methods=["GET"])
def trigger_error():
    logger.error(f"Simulated error triggered ({STUDENT_TAG})")
    return jsonify({"error": "Simulated internal error"}), 500

@app.route("/metrics", methods=["GET"])
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == "__main__":
    logger.info(f"Starting app on port 5000 ({STUDENT_TAG})")
    app.run(host="0.0.0.0", port=5000)
