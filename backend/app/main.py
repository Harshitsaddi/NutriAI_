
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine
from app import models
from app.routes import auth, profile, food_logs, foods, chatbot


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="NutriAI API",
    description="Backend API for NutriAI Diet and Nutrition Assistant",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Existing routes
app.include_router(foods.router)
app.include_router(auth.router)
app.include_router(profile.router)
app.include_router(food_logs.router)

# New AI chatbot route
app.include_router(chatbot.router)


@app.get("/")
def home():
    return {
        "message": "Welcome to NutriAI API!",
        "status": "Backend is running",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "NutriAI",
        "database": "connected",
    }
