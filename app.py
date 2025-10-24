from flask import Flask, jsonify
import os
app = Flask(__name__)

@app.get("/")
def home():
    return jsonify(status="ok", stack="flask", msg="Hello from Flask in Docker!")

@app.get("/health")
def health():
    return "ok", 200

if __name__ == "__main__":
    port = int(os.getenv("PORT", "8000"))
    app.run(host="0.0.0.0", port=port)

