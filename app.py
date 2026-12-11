import logging
from flask import Flask, jsonify

logging.basicConfig(level=logging.INFO)
app = Flask(__name__)
app.logger.info("SERVICERUNNING")


@app.route("/")
def index():
    app.logger.info("SERVICERUNNING")
    return jsonify(status="OK", message="SERVICERUNNING on port 8000"), 200


@app.route("/health")
def health():
    return jsonify(status="healthy"), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
