import psutil
import time
from flask import Flask, jsonify
from flask_cors import CORS

import logging
from datetime import datetime

app = Flask(__name__)
CORS(app)

print("--- DEBUG: Script has started! ---")

@app.route("/stats")
def stats():
    cpu = psutil.cpu_percent(interval= 0.5)
    mem = psutil.virtual_memory()
    return jsonify({
        "cpu" : cpu,
        "ram" : mem.percent,
        "ram_used_gb": round(mem.used/ 1e9, 1),
        "ram_total_gb": round(mem.total / 1e9, 1)
    })

if __name__ == "__main__":
    app.run(port = 5001)
    
