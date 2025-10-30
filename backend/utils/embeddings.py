import os
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter
from utils.youtube_utils import fetch_transcript, load_transcript, extract_video_id
from config import EMBEDDING_MODEL, HUGGINGFACE_API_KEY


# ---------- Directories ----------
TRANSCRIPT_DIR = "data/transcripts"
EMBEDDINGS_DIR = "data/embeddings"
os.makedirs(TRANSCRIPT_DIR, exist_ok=True)
os.makedirs(EMBEDDINGS_DIR, exist_ok=True)

# ---------- Load Embedding Model ----------
def get_embedding_model():
    print(f"[INFO] Loading embedding model: {EMBEDDING_MODEL}")
    return HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        cache_folder="models",
        model_kwargs={"use_auth_token": HUGGINGFACE_API_KEY} if HUGGINGFACE_API_KEY else {}
    )


# ---------- Split Text into Chunks ----------
def split_text(text: str):
    """
    Splits the transcript text into smaller chunks for embedding.
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )
    chunks = splitter.split_text(text)
    print(f"[INFO] Split transcript into {len(chunks)} chunks.")
    return chunks

# ---------- Create and Store Embeddings ----------
def create_embeddings_from_youtube(url: str):
    """
    1️⃣ Fetches transcript from YouTube (or loads cached version)
    2️⃣ Splits it into chunks
    3️⃣ Generates embeddings
    4️⃣ Saves to Chroma vector database
    """
    # Extract and fetch transcript
    video_id = extract_video_id(url)
    transcript_text = load_transcript(video_id) or fetch_transcript(url)
    chunks = split_text(transcript_text)

    # Initialize embedding model
    embedder = get_embedding_model()

    # Define Chroma DB path for this video
    persist_dir = os.path.join(EMBEDDINGS_DIR, video_id)
    os.makedirs(persist_dir, exist_ok=True)

    # Create and persist Chroma vectorstore
    vectorstore = Chroma.from_texts(
        texts=chunks,
        embedding=embedder,
        persist_directory=persist_dir
    )
    vectorstore.persist()
    print(f"[INFO] Embeddings created and saved at: {persist_dir}")
    return persist_dir

# ---------- Load Existing Embeddings ----------
def load_embeddings(video_id: str):
    """
    Loads a Chroma vectorstore for a given YouTube video ID.
    Returns None if not found.
    """
    persist_dir = os.path.join(EMBEDDINGS_DIR, video_id)
    if os.path.exists(persist_dir):
        embedder = get_embedding_model()
        print(f"[INFO] Loading embeddings for {video_id}")
        return Chroma(
            persist_directory=persist_dir,
            embedding_function=embedder
        )
    else:
        print(f"[WARN] No embeddings found for {video_id}")
        return None
