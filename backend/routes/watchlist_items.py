from flask import Blueprint, jsonify

from schema import WatchlistItem


watchlist_items_bp = Blueprint("watchlist_items", __name__)


@watchlist_items_bp.get("/api/watchlist-items")
def get_watchlist_items():
    items = WatchlistItem.query.order_by(WatchlistItem.id).all()
    return jsonify([
        {
            "id": item.id,
            "user_id": item.user_id,
            "title": item.title,
            "status": item.status,
        }
        for item in items
    ])
