import os
import socket
from flask import Flask, jsonify

app = Flask(__name__)
APP_VERSION = "1.0.0"
MESSAGE = "Welcome to Python DevOps!"

@app.route('/')
def home():
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Loksai ETA</title></head>
<body style="font-family:Arial;text-align:center;margin:80px;color:#142747">
<h1>{MESSAGE}</h1><h2>Loksai ETA</h2>
<p>Python Flask | GitHub | Jenkins | Docker | Kubernetes</p>
<h3>Application Version: {APP_VERSION}</h3>
<p>Build: {os.getenv('BUILD_VERSION', 'local')}</p>
</body></html>'''

@app.route('/health')
def health():
    return jsonify(status='ok')

@app.route('/api/version')
def version():
    return jsonify(version=APP_VERSION, build=os.getenv('BUILD_VERSION', 'local'), hostname=socket.gethostname())

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8080)
