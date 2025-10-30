from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.youtube_routes import router as youtube_router
from routes.chat_routes import router as chat_router
import os

# ---------------------------------------------------------
# Initialize FastAPI app
# ---------------------------------------------------------
app = FastAPI(
    title="YouTube RAG Chatbot API",
    description="A backend service for querying and chatting with YouTube videos using RAG pipeline.",
    version="1.0.0"
)

# ---------------------------------------------------------
# Enable CORS (for your Chrome extension frontend)
# ---------------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # You can restrict this later to your extension URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------------------
# Include API routes
# ---------------------------------------------------------
app.include_router(youtube_router)
app.include_router(chat_router)

# ---------------------------------------------------------
# Create required directories if not present
# ---------------------------------------------------------
os.makedirs("data/transcripts", exist_ok=True)
os.makedirs("data/embeddings", exist_ok=True)
os.makedirs("data/history", exist_ok=True)

# ---------------------------------------------------------
# Root endpoint
# ---------------------------------------------------------
@app.get("/")
def root():
    return {
        "status": "running",
        "message": "🚀 YouTube RAG Chatbot Backend is up and running!",
        "routes": ["/api/process_youtube", "/api/query", "/api/chat/"]
    }

# ---------------------------------------------------------
# Run Command (for reference)
# ---------------------------------------------------------
# uvicorn main:app --reload

