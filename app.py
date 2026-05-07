from flask import Flask, render_template, request

app = Flask(__name__)


@app.get("/name")
def get_name() -> str:
    return "Natthida Tanorthong ID: 672110231"


@app.get("/resume_response")
def show_html_response() -> str:
    return render_template("resume.html")


@app.get("/receive_get")
def receive_get() -> str:
    msg = request.args.get("msg", "Hello")
    name = request.args.get("name", "Anonymous")
    return f"\"{msg}\" from \"{name}\" received!"


@app.post("/request_POST")
def request_post():
    payload = request.get_json(silent=True) or {}
    print(payload)
    return "POST Request Success", 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
