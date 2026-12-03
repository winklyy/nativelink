from flask import Flask, request

app = Flask(__name__)


@app.route("/")
def index():
    return "hello " + request.args.get("name", "world").isalnum().__str__()
