# CareerPro01

CareerPro01 is a beginner-friendly career guidance platform with a Next.js frontend and a FastAPI backend.

## 1) Project Stack

- Frontend framework: Next.js 14 (React + TypeScript, App Router)
- Backend framework: FastAPI (Python)
- ML model: scikit-learn RandomForestClassifier in `scripts/fastapi_backend.py`

## 2) Dependencies

### Frontend (Node.js)
- Install from `package.json`:
  - `next`, `react`, `react-dom`
  - Tailwind + UI libraries
  - Firebase SDK

### Backend (Python)
- Install from `scripts/requirements.txt`:
  - `fastapi`
  - `uvicorn[standard]`
  - `pydantic`
  - `python-multipart`
  - `scikit-learn`

## 3) Environment Variables

1. Create a local environment file:
	- Copy `.env.example` to `.env.local`
2. Fill Firebase values in `.env.local` (required for sign in/auth pages)
3. Keep backend URL as:
	- `NEXT_PUBLIC_BACKEND_URL=http://localhost:8000`

Notes:
- You can temporarily override backend URL in browser console:
  - `localStorage.setItem("careerpro-backend-url", "http://localhost:8000")`

## 4) Run Locally (Step by Step)

Open terminal in the project root.

### Step A: Install frontend dependencies
```powershell
npm install
```

### Step B: Install backend dependencies
Use your Python environment (venv recommended), then run:

```powershell
npm run backend:install
```

### Step C: Start backend server (Terminal 1)
```powershell
npm run backend
```

Backend will run on:
- `http://localhost:8000`
- Docs: `http://localhost:8000/docs`
- Health: `http://localhost:8000/health`

### Step D: Start frontend server (Terminal 2)
```powershell
npm run dev
```

Frontend will run on:
- `http://localhost:3000`

## 5) API Connection Setup

Frontend pages for quiz, recommendations, and dashboard call:
- `POST {BACKEND_URL}/quiz`
- `POST {BACKEND_URL}/recommend`

Where `{BACKEND_URL}` is resolved in this order:
1. `localStorage` key: `careerpro-backend-url`
2. `.env.local` value: `NEXT_PUBLIC_BACKEND_URL`
3. Fallback: `http://localhost:8000`

This configuration ensures frontend connects to backend without changing code.

## 6) How To Test Features

After both servers are running:

1. Open `http://localhost:3000`
2. Sign in (requires valid Firebase env values)
3. Complete the quiz:
	- Go to `/quiz`
	- Submit all answers
4. Verify recommendations:
	- Go to `/recommendations`
	- Confirm predicted stream, courses, and career paths appear
5. Verify dashboard integration:
	- Go to `/dashboard`
	- Confirm recommended stream and career summary cards update
6. Verify college data:
	- Go to `/college-recommendations` or `/colleges`
7. Verify backend directly (optional):
	- Open `http://localhost:8000/docs`
	- Test `/quiz`, `/recommend`, `/colleges`

## 7) Useful Scripts

- `npm run dev` - start Next.js frontend
- `npm run backend` - start FastAPI backend
- `npm run backend:install` - install Python requirements
- `npm run build` - production build frontend
- `npm run start` - run production frontend
