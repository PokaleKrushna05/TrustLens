from flask import Flask
from flask_cors import CORS
from routes.analyze import analyze_bp

app = Flask(__name__)

# Allow React frontend
CORS(app, resources={r"/*": {"origins": "http://localhost:5173"}})

app.register_blueprint(analyze_bp)

@app.route("/")
def home():
    return {
        "project": "TrustLens",
        "status": "Running"
    }

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)