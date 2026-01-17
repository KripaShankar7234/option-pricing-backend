from flask import Flask
from flask_cors import CORS
from routes.option_routes import option_bp

app = Flask(__name__)
CORS(app)

app.register_blueprint(option_bp, url_prefix="/api")

@app.route("/")
def home():
    return {"status": "Backend running"}

if __name__ == "__main__":
    app.run(debug=True)
