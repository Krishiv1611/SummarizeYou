import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# -----------------------------
# API Keys
# -----------------------------
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
HUGGINGFACE_API_KEY = os.getenv("HUGGINGFACEHUB_API_TOKEN")

if not GROQ_API_KEY:
    print("[WARN] ⚠️ GROQ_API_KEY not found in environment!")
if not HUGGINGFACE_API_KEY:
    print("[WARN] ⚠️ HUGGINGFACEHUB_API_TOKEN not found in environment!")

# -----------------------------
# Models
# -----------------------------
MODEL_NAME = os.getenv("MODEL_NAME", "llama-3.3-70b-versatile")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")

# -----------------------------
# Directories
# -----------------------------
DATA_DIR = "data"
TRANSCRIPT_DIR = os.path.join(DATA_DIR, "transcripts")
EMBEDDINGS_DIR = os.path.join(DATA_DIR, "embeddings")
HISTORY_DIR = os.path.join(DATA_DIR, "history")

# Ensure directories exist
os.makedirs(TRANSCRIPT_DIR, exist_ok=True)
os.makedirs(EMBEDDINGS_DIR, exist_ok=True)
os.makedirs(HISTORY_DIR, exist_ok=True)

