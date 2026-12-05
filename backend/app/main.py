
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Strings API",
    description="Backend API for Strings - Your Virtual Guitar Companion",
    version="0.1.0",
)

# Allow our React frontend to communicate with the backend.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to Strings API!",
        "status": "running",
    }


@app.get("/api/v1/health")
async def health_check():
    return {
        "application": "Strings",
        "status": "healthy",
        "version": "0.1.0",
    }
