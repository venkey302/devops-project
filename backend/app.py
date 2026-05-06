from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/health')
def health():
    return jsonify({"status": "healthy"})

@app.route('/api/tasks')
def tasks():
    return jsonify([
        {"id": 1, "task": "Learn Docker",     "done": True},
        {"id": 2, "task": "Learn Kubernetes", "done": False},
        {"id": 3, "task": "Deploy on AWS",    "done": False}
    ])

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
