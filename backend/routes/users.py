from flask import Blueprint, jsonify

from schema import User


users_bp = Blueprint("users", __name__)


@users_bp.get("/api/users")
def get_users():
    users = User.query.order_by(User.id).all()
    return jsonify([{"id": user.id, "name": user.name} for user in users])
