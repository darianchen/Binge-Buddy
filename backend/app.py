import os

from dotenv import load_dotenv
from flask import Flask, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text

load_dotenv()

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
    "DATABASE_URL", "postgresql+psycopg2://localhost/binge_buddy"
)
CORS(app)
db = SQLAlchemy(app)


@app.get("/api/health")
def health():
    try:
        db.session.execute(text("SELECT 1"))
        database = "connected"
    except Exception:
        database = "unavailable"
    return jsonify(status="ok", app="Binge Buddy", database=database)


if __name__ == "__main__":
    # Port 5000 is taken by AirPlay Receiver on macOS.
    app.run(debug=True, port=5001)
