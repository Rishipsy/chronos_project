# Chronos

A full-stack application built with Next.js (App Router) and FastAPI.

## Prerequisites
- Node.js 18+
- Python 3.10+
- PostgreSQL

## Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start the development server:
   ```bash
   npm run dev
   ```
The frontend will be available at `http://localhost:3000`.

## Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: .\venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Configure the database URL. Create a `.env` file or export the variable:
   ```bash
   export DATABASE_URL="postgresql://user:password@localhost:5432/chronos"
   ```
5. Run database migrations:
   ```bash
   alembic upgrade head
   ```
6. Start the FastAPI server:
   ```bash
   uvicorn app.main:app --reload
   ```
The backend API will be available at `http://localhost:8000`.
API documentation will be available at `http://localhost:8000/docs`.
