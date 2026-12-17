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
