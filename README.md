# NutriAI

NutriAI is a diet and nutrition assistant: it calculates calorie and macro targets, keeps a food diary, shows reports, and includes a nutrition chatbot.

- **backend/** – FastAPI + PostgreSQL API
- **frontend/** – Next.js (React) web app

## Run locally

### 1. Database
Create a PostgreSQL database and user, for example:
```sql
CREATE ROLE nutriai LOGIN PASSWORD 'change_me';
CREATE DATABASE nutriai OWNER nutriai;
```

### 2. Backend
```bash
cd backend
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env          # then edit .env with your values
uvicorn app.main:app --reload --port 8000
```
Tables are created automatically on first start. API docs: http://127.0.0.1:8000/docs

### 3. Frontend
```bash
cd frontend
npm ci
npm run dev                   # http://localhost:3000
```
Optional: copy `frontend/.env.example` to `frontend/.env.local` to change the API address (defaults to `http://127.0.0.1:8000`).

## Tests
```bash
cd backend
pip install -r requirements-dev.txt
pytest
```
The tests use the database in `backend/.env`, so point it at a test database.

## Configuration

| Variable | Required | Purpose |
|---|---|---|
| `DATABASE_URL` | yes | PostgreSQL connection string |
| `JWT_SECRET` | yes | Secret for signing login tokens. Use a long random value in production |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | no | Login lifetime, default 1440 |
| `GEMINI_API_KEY` | for chatbot | Google Gemini API key |
| `GEMINI_MODEL` | no | Default `gemini-3.5-flash-lite` |
| `FRONTEND_ORIGINS` | yes in production | Comma-separated frontend URLs allowed by CORS |
| `NEXT_PUBLIC_API_URL` (frontend) | yes in production | Public URL of the backend API |

## Deployment notes
- Set every variable above on the hosting platform. Never commit `.env` files.
- Backend: run `uvicorn app.main:app --host 0.0.0.0 --port $PORT` (or the platform's start command) against a managed PostgreSQL database.
- Frontend: build with `NEXT_PUBLIC_API_URL` set to the backend's public URL, then `npm run start` (or deploy to a Next.js host).
- Set `FRONTEND_ORIGINS` on the backend to the frontend's public URL.

## How login works
Login returns a signed token. The frontend keeps it for the browser session and sends it with each request. All food diary, profile, and chatbot endpoints act only on the logged-in user's data.
