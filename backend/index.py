# Vercel entry point for the FastAPI backend.
# Vercel looks for an `app` object in this file and serves it as a Python function.
from app.main import app  # noqa: F401
