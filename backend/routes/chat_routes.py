from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, HttpUrl
from utils.rag_utils import run_rag_pipeline
from utils.youtube_utils import extract_video_id
from utils.history import load_chat_history, append_message

router = APIRouter(prefix="/api/chat", tags=["Chat"])

class ChatRequest(BaseModel):
    url: HttpUrl
    message: str


@router.post("/")
def chat_with_youtube(request: ChatRequest):
    """
    POST /api/chat/
    Handles multi-turn conversations with stored chat history.
    """
    try:
        url = str(request.url)
        video_id = extract_video_id(url)
        message = request.message

        # Load existing history
        history = load_chat_history(video_id)

        # Prepare prompt with recent turns
        context = "\n".join(
            [f"{turn['role'].upper()}: {turn['content']}" for turn in history[-5:]]
        )
        prompt = f"""
You are an assistant helping summarize and explain a YouTube video.
Video URL: {url}

Conversation so far:
{context}

User: {message}
Assistant:
"""

        # Append user message
        append_message(video_id, "user", message)

        # Run retrieval-augmented generation
        answer = run_rag_pipeline(url, prompt)

        # Append assistant reply
        updated_history = append_message(video_id, "assistant", answer)

        return {
            "status": "success",
            "answer": answer,
            "history": updated_history[-10:]  # return last 10 turns
        }

    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"[ERROR] Chat failed: {e}")
        raise HTTPException(status_code=500, detail=f"Chat failed: {str(e)}")
