# Binge Buddy

Track TV shows, compare watchlists with a friend, and figure out which streaming services are worth keeping.

## Stack
- **Frontend:** React (Vite) — `frontend/`
- **Backend:** Flask — `backend/`
- **Database:** PostgreSQL

## Running locally

### Database
```bash
createdb binge_buddy
```

### Reset and seed sample data
```bash
cd backend
source .venv/bin/activate
python seed.py
```
**This deletes and recreates the app tables every time it runs**, then adds a
few sample users and shows. Do not run it if you need to keep your data.

### Backend (http://localhost:5001)
```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python app.py
```

### Frontend (http://localhost:5173)
```bash
cd frontend
npm install
npm run dev
```

# TODO
- bonus: make a separate seed reset script and have the seed script call it
- learn basic MD
-