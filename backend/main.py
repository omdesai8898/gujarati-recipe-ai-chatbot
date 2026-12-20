"""
Main FastAPI Application Entry Point for Gujarati Recipe AI Chatbot.
"""
import os
from contextlib import asynccontextmanager
from dotenv import load_dotenv

# Load environment variables from .env if present
load_dotenv()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.database.session import init_db, SessionLocal
from backend.services.recipe_service import seed_recipes_if_empty
from backend.rag.vector_store import get_vector_store
from backend.api.recipes import router as recipes_router
from backend.api.chat import router as chat_router
from backend.api.favorites import router as favorites_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialize SQLite tables and seed data
    print("[Startup] Initializing database tables...")
    init_db()
    with SessionLocal() as db:
        seed_recipes_if_empty(db)

    # Pre-warm FAISS vector index
    print("[Startup] Initializing FAISS vector index...")
    get_vector_store()
    print("[Startup] Gujarati Recipe AI backend ready!")
    yield
    print("[Shutdown] Cleaning up resources...")

app = FastAPI(
    title="Gujarati Recipe AI Chatbot API",
    description="Your Personal Gujarati Cooking Assistant - Powered by RAG, FAISS & Multilingual NLP",
    version="1.0.0",
    lifespan=lifespan
)

# CORS configuration for Vite React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(recipes_router)
app.include_router(chat_router)
app.include_router(favorites_router)

@app.get("/")
def root():
    return {
        "app": "Gujarati Recipe AI Chatbot API",
        "tagline": "Discover the Taste of Gujarat with AI",
        "version": "1.0.0",
        "docs_url": "/docs",
        "status": "online"
    }

@app.get("/api/health")
def health_check():
    vector_store = get_vector_store()
    return {
        "status": "healthy",
        "total_recipes_indexed": vector_store.index.ntotal if vector_store.index else 0,
        "database": "connected",
        "llm_configured": bool(os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY"))
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
