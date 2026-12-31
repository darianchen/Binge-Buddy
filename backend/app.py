import os

from dotenv import load_dotenv
from flask import Flask, jsonify
from flask_cors import CORS
from sqlalchemy import text
from schema import db
from routes.users import users_bp
from routes.watchlist_items import watchlist_items_bp

load_dotenv()

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
    "DATABASE_URL", "postgresql+psycopg2://localhost/binge_buddy"
)
CORS(app)
db.init_app(app)
app.register_blueprint(users_bp)
app.register_blueprint(watchlist_items_bp)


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
