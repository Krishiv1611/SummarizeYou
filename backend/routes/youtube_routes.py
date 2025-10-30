from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, HttpUrl
from utils.rag_utils import run_rag_pipeline
from utils.embeddings import create_embeddings_from_youtube
from utils.youtube_utils import extract_video_id, load_transcript

router = APIRouter(prefix="/api", tags=["YouTube RAG"])

# ---------- Request Models ----------
class YouTubeURLRequest(BaseModel):
    url: HttpUrl

class QueryRequest(BaseModel):
    url: HttpUrl
    question: str


# ---------- Route 1: Process YouTube URL ----------
@router.post("/process_youtube")
def process_youtube_video(request: YouTubeURLRequest):
    """
    Endpoint: POST /api/process_youtube
    - Fetches transcript
    - Generates embeddings (if not already present)
    """
    try:
        url = str(request.url)
        video_id = extract_video_id(url)
        transcript_exists = load_transcript(video_id)

        if transcript_exists:
            msg = f"Transcript already exists for video ID {video_id}. Reusing cached version."
        else:
            msg = f"Transcript not found. Fetching and creating embeddings for {video_id}..."
            create_embeddings_from_youtube(url)

        return {"status": "success", "message": msg, "video_id": video_id}

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to process video: {str(e)}")


# ---------- Route 2: Ask Query ----------
@router.post("/query")
def query_youtube_video(request: QueryRequest):
    """
    Endpoint: POST /api/query
    - Accepts YouTube URL + user question
    - Runs full RAG pipeline
    - Returns LLM-generated answer
    """
    try:
        url = str(request.url)
        question = request.question

        print(f"[INFO] Running RAG pipeline for: {url}")
        answer = run_rag_pipeline(url, question)

        return {"status": "success", "answer": answer}

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Query failed: {str(e)}")
