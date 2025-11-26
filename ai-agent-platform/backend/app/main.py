from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
from contextlib import asynccontextmanager

from .config import settings
from .routers import projects, chat, files


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager for startup and shutdown events"""
    # Startup
    print("🚀 Starting AI Agent Platform...")

    # Connect to MongoDB
    app.state.mongo_client = AsyncIOMotorClient(settings.MONGODB_URL)
    app.state.db = app.state.mongo_client[settings.DATABASE_NAME]

    print("✅ Connected to MongoDB")
    print(f"✅ Claude Model: {settings.CLAUDE_MODEL}")

    yield

    # Shutdown
    print("👋 Shutting down...")
    app.state.mongo_client.close()


app = FastAPI(
    title="AI Agent Platform API",
    description="Backend for AI-powered application builder",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(projects.router)
app.include_router(chat.router)
app.include_router(files.router)


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "AI Agent Platform API",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "database": "connected"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
