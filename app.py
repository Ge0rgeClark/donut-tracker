import requests
from flask import Flask, jsonify, render_template, request as flask_request

app = Flask(__name__)

API_BASE = "https://api.donutsmp.net"
API_KEY = "95b4d4b27c4a4deb89b9762cf558f517"


def _headers():
    return {"Authorization": f"Bearer {API_KEY}"}


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/listings")
def listings():
    page = flask_request.args.get("page", 1, type=int)
    search = flask_request.args.get("search", "")
    sort = flask_request.args.get("sort", "recently_listed")

    body = {}
    if search:
        body["search"] = search
    if sort:
        body["sort"] = sort

    try:
        resp = requests.get(
            f"{API_BASE}/v1/auction/list/{page}",
            headers=_headers(),
            json=body,
            timeout=10,
        )
        return jsonify(resp.json()), resp.status_code
    except requests.RequestException as e:
        return jsonify({"error": str(e)}), 502


@app.route("/api/transactions")
def transactions():
    page = flask_request.args.get("page", 1, type=int)
    try:
        resp = requests.get(
            f"{API_BASE}/v1/auction/transactions/{page}",
            headers=_headers(),
            timeout=10,
        )
        return jsonify(resp.json()), resp.status_code
    except requests.RequestException as e:
        return jsonify({"error": str(e)}), 502


if __name__ == "__main__":
    app.run(debug=True, port=5000)
