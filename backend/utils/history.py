import os
import json
from datetime import datetime
from config import HISTORY_DIR

def _get_history_file(video_id: str, user_id: str | None = None):
    if user_id:
        filename = f"{video_id}__{user_id}.json"
    else:
        filename = f"{video_id}.json"
    return os.path.join(HISTORY_DIR, filename)

def load_chat_history(video_id: str, user_id: str | None = None):
    path = _get_history_file(video_id, user_id)
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_chat_history(video_id: str, history: list, user_id: str | None = None):
    path = _get_history_file(video_id, user_id)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=2, ensure_ascii=False)

def append_message(video_id: str, role: str, content: str, user_id: str | None = None):
    history = load_chat_history(video_id, user_id)
    history.append({
        "role": role,
        "content": content,
        "timestamp": datetime.now().isoformat()
    })
    save_chat_history(video_id, history, user_id)
    return history


