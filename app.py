from flask import Flask, request

app = Flask(__name__)


@app.route("/")
def index():
    return "hello " + request.args.get("name", "world").isalnum().__str__()


@app.route("/calc")
def calc():
    return str(eval(request.args.get("expr", "1")))
