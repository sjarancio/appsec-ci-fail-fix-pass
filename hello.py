# Shamelessly copied from http://flask.pocoo.org/docs/quickstart/
from flask import Flask, request
import base64, pickle

app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Hello World!'

if __name__ == '__main__':
    app.run()

# ❌ Deliberately unsafe: user-controlled pickle deserialization (CodeQL High)
@app.route("/echo")
def echo():
    data_b64 = request.args.get("data", "")
    obj = pickle.loads(base64.b64decode(data_b64))
    return str(obj)
