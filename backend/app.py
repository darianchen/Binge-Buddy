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


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)


class WatchlistItem(db.Model):
    __tablename__ = "watchlist_items"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    status = db.Column(db.String(30), nullable=False, default="want_to_watch")
    created_at = db.Column(
        db.DateTime(timezone=True), nullable=False, server_default=db.func.now()
    )

    user = db.relationship("User", backref="watchlist_items")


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
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5001)
