try:
    from flask import Flask, jsonify, request
except ImportError:
    Flask = None


if Flask is not None:
    app = Flask(__name__)

    @app.route("/webhook", methods=["POST"])
    def webhook():
        payload = request.json
        return jsonify({"message": f"Received event: {payload['event']}"})


def process_webhook(payload):
    """Process incoming webhook JSON payload."""
    return f"Received event: {payload['event']}"


if __name__ == "__main__":
    print(process_webhook({"event": "user.created"}))
