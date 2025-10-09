from flask import Flask, request, jsonify
import base64, json  # add json, you can remove pickle now

app = Flask(__name__)

@app.route("/")
def hello():
    return "Hello, World!"

# ✅ Safe: JSON instead of pickle
@app.route("/echo")
def echo():
    data_b64 = request.args.get("data", "")
    payload = base64.b64decode(data_b64).decode("utf-8")
    obj = json.loads(payload)
    return jsonify(obj)

