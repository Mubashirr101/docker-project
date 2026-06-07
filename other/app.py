from flask import Flask, jsonify
import os
import socket

app = Flask(__name__)

# A little in-memory counter (resets on container restart — good Docker lesson!)
visit_count = 0

@app.route("/")
def home():
    global visit_count
    visit_count += 1
    return f"""
    <html>
    <head>
        <title>Flask + Docker</title>
        <style>
            body {{ font-family: sans-serif; max-width: 600px; margin: 60px auto; padding: 0 20px; background: #f5f5f5; }}
            h1 {{ color: #2c3e50; }}
            .card {{ background: white; border-radius: 8px; padding: 20px; margin: 16px 0; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
            code {{ background: #eee; padding: 2px 6px; border-radius: 4px; font-size: 0.9em; }}
            a {{ color: #3498db; }}
        </style>
    </head>
    <body>
        <h1>🐳 Flask + Docker</h1>

        <div class="card">
            <strong>Visits this session:</strong> {visit_count}<br>
            <small>(resets when the container restarts)</small>
        </div>

        <div class="card">
            <strong>Container hostname:</strong> <code>{socket.gethostname()}</code><br>
            <strong>ENV var MESSAGE:</strong> <code>{os.environ.get("MESSAGE", "not set")}</code>
        </div>

        <div class="card">
            Try these routes:<br>
            <a href="/health">/health</a> — health check endpoint<br>
            <a href="/env">/env</a> — show environment variables<br>
            <a href="/info">/info</a> — container info as JSON
        </div>
    </body>
    </html>
    """

@app.route("/health")
def health():
    return jsonify({"status": "ok"}), 200

@app.route("/env")
def env():
    # Only shows non-sensitive env vars
    safe_keys = ["MESSAGE", "FLASK_ENV", "HOSTNAME", "PATH"]
    return jsonify({k: os.environ.get(k, "not set") for k in safe_keys})

@app.route("/info")
def info():
    return jsonify({
        "hostname": socket.gethostname(),
        "visits": visit_count,
        "message": os.environ.get("MESSAGE", "not set"),
        "python_version": os.popen("python --version").read().strip(),
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)