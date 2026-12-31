from app import app
from schema import User, WatchlistItem, db


with app.app_context():
    db.drop_all()
    db.create_all()

    alex = User(name="Alex")
    sam = User(name="Sam")

    db.session.add_all([alex, sam])

    db.session.add_all(
        [
            WatchlistItem(user=alex, title="The Bear", status="watching"),
            WatchlistItem(user=alex, title="Severance"),
            WatchlistItem(user=sam, title="The Bear", status="finished"),
        ]
    )
    db.session.commit()

    print("Database reset and sample data added.")
