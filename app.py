from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello, World! Your Flask app is running."

@app.route("/api/data", methods=["POST"])
def get_data():
    data = request.get_json()
    return jsonify({"received": data, "status": "success"})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
