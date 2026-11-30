from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app import config
from app import models  # noqa: F401  (registers models with Base)
from app.database import Base, engine
from app.routes import auth, chatbot, food_logs, foods, profile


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
    allow_origins=config.FRONTEND_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(profile.router)
app.include_router(foods.router)
app.include_router(food_logs.router)
app.include_router(chatbot.router)


@app.get("/")
def home():
    return {"message": "Welcome to NutriAI API!", "status": "Backend is running"}


@app.get("/health")
def health_check():
    return {"status": "healthy", "application": "NutriAI"}
