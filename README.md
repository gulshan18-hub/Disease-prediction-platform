# Disease Prediction Platform

## Overview
A full-stack application with a FastAPI backend, a React + Vite frontend, PostgreSQL database, and a placeholder ML model pipeline for disease prediction.

> This is a demo app and not medical advice.

## Project Structure
- `backend/` - FastAPI backend, ML training and inference, auth, history storage
- `frontend/` - React UI
- `docker-compose.yml` - runs backend, frontend, and database

## Setup
1. Copy `.env.example` to `.env`
2. Create the model artifact:
   - `python backend/app/ml/train_model.py`
3. Start the backend:
   - `cd backend`
   - `uvicorn app.main:app --reload --host 0.0.0.0 --port 8000`
4. Start the frontend:
   - `cd frontend`
   - `npm install`
   - `npm run dev`
5. Alternatively, run with Docker Compose:
   - `docker compose up --build`

## Notes
- The backend currently uses synthetic placeholder data. Replace it with a real dataset in `backend/app/ml/train_model.py`.
- The frontend login/signup pages store the JWT in `localStorage` for demo purposes only.
- Add real medical disclaimers before deploying.
