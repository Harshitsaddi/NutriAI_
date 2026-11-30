# Deploying NutriAI on Vercel

The repo holds two apps. Deploy each as its own Vercel project from the same GitHub repo.

## 1. Database
Create a hosted PostgreSQL database (for example Neon, Supabase, or Vercel Postgres).
Copy its connection string. It should look like `postgresql+psycopg2://user:password@host/dbname?sslmode=require`.
(Change `postgresql://` to `postgresql+psycopg2://` if the provider gives you the shorter form.)

## 2. Backend project
1. Vercel → **Add New → Project** → import this repo.
2. **Root Directory:** `backend`. Framework preset: *Other* (Vercel detects `index.py` automatically).
3. **Environment variables:**
   - `DATABASE_URL` – the connection string from step 1
   - `JWT_SECRET` – a long random string (e.g. `openssl rand -hex 32`)
   - `GEMINI_API_KEY` – optional, needed for the chatbot
   - `FRONTEND_ORIGINS` – your frontend's URL, e.g. `https://nutriai-web.vercel.app` (fill in after step 3, then redeploy)
4. Deploy. Check `https://<backend-url>/health` returns `{"status":"healthy",...}`.

## 3. Frontend project
1. Vercel → **Add New → Project** → import the same repo again.
2. **Root Directory:** `frontend`. Framework preset: *Next.js* (auto-detected).
3. **Environment variables:**
   - `NEXT_PUBLIC_API_URL` – the backend URL from step 2, e.g. `https://nutriai-api.vercel.app` (no trailing slash)
4. Deploy.

## 4. Connect them
Copy the frontend's URL into the backend's `FRONTEND_ORIGINS` variable and redeploy the backend. Without this, the browser blocks API calls (CORS).

## Local check before deploying
```bash
cd backend && pytest          # needs DATABASE_URL and JWT_SECRET in backend/.env
cd frontend && npm run build
```
