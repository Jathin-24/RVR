from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import init_db
from routes import auth_router, documents_router, chat_router
from config import settings
import os

from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialize database and create necessary directories on startup"""
    # Initialize database
    init_db()
    
    # Create upload directory
    os.makedirs(settings.UPLOAD_DIRECTORY, exist_ok=True)
    
    # Create chroma directory
    os.makedirs(settings.CHROMA_PERSIST_DIRECTORY, exist_ok=True)
    
    print("✅ Database initialized")
    print("✅ Upload directory created")
    print("✅ Vector database directory created")
    print(f"🚀 Server starting on http://localhost:8000")
    print(f"📚 API docs available at http://localhost:8000/docs")
    yield

# Create FastAPI app
app = FastAPI(
    title="RVR & JC College RAG Chatbot API",
    description="AI-powered document retrieval and question answering system",
    version="1.0.0",
    lifespan=lifespan
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],  # React dev servers
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
# app.include_router(auth_router)
app.include_router(documents_router)
app.include_router(chat_router)


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "RVR & JC College RAG Chatbot API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
