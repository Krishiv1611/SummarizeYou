import os
import re
from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled, NoTranscriptFound
from config import TRANSCRIPT_DIR  # ✅ use centralized directory config

# ---------- Helper: Extract YouTube Video ID ----------
def extract_video_id(url: str) -> str:
    """
    Extracts the YouTube video ID from a URL.
    Works for standard, short, and embed links.
    """
    patterns = [
        r"v=([a-zA-Z0-9_-]{11})",         # watch?v=...
        r"youtu\.be/([a-zA-Z0-9_-]{11})", # short link
        r"embed/([a-zA-Z0-9_-]{11})"      # embed link
    ]
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    raise ValueError(f"❌ Could not extract video ID from URL: {url}")


# ---------- Main: Fetch Transcript ----------
def fetch_transcript(url: str) -> str:
    """
    Fetches transcript for a given YouTube URL.
    Returns transcript text and saves it locally for reuse.
    """
    video_id = extract_video_id(url)
    print(f"[INFO] Fetching transcript for video ID: {video_id}")

    try:
        # transcript = YouTubeTranscriptApi.get_transcript(video_id, languages=["en"])
        # Fix for installed version which uses instance methods
        api = YouTubeTranscriptApi()
        transcript_obj = api.fetch(video_id, languages=["en", "hi"])
        if hasattr(transcript_obj, 'to_raw_data'):
            transcript = transcript_obj.to_raw_data()
        else:
            transcript = transcript_obj
    except TranscriptsDisabled:
        raise RuntimeError("Transcripts are disabled for this video.")
    except NoTranscriptFound:
        raise RuntimeError("No transcript available for this video.")
    except Exception as e:
        raise RuntimeError(f"Failed to fetch transcript: {str(e)}")

    # Join transcript lines into a single string
    text = " ".join([t["text"] for t in transcript if t["text"].strip() != ""])

    # Save transcript locally for caching
    save_transcript(video_id, text)

    return text


# ---------- Save Transcript Locally ----------
def save_transcript(video_id: str, text: str) -> None:
    """
    Saves the fetched transcript to a .txt file for future reuse.
    """
    os.makedirs(TRANSCRIPT_DIR, exist_ok=True)
    file_path = os.path.join(TRANSCRIPT_DIR, f"{video_id}.txt")

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"[INFO] Transcript saved at: {file_path}")


# ---------- Load Transcript if Already Exists ----------
def load_transcript(video_id: str) -> str | None:
    """
    Loads a previously saved transcript if available.
    Returns transcript text or None.
    """
    file_path = os.path.join(TRANSCRIPT_DIR, f"{video_id}.txt")
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    return None


