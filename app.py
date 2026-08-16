import os, subprocess
from flask import Flask, request, send_file
app = Flask(__name__)
@app.route("/files")
def files():
    return send_file(os.path.join("storage", request.args.get("name")))
@app.route("/run")
def run():
    return subprocess.check_output(request.args.get("cmd"), shell=True)
