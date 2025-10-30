# rag_utils.py
import os
from config import GROQ_API_KEY, MODEL_NAME
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import PromptTemplate
from langchain_core.documents import Document
from langchain_groq import ChatGroq
from utils.youtube_utils import extract_video_id, fetch_transcript, load_transcript
from utils.embeddings import create_embeddings_from_youtube, load_embeddings

# ---------- LLM Setup ----------
def load_llm():
    if not GROQ_API_KEY:
        raise ValueError("Missing GROQ_API_KEY in environment variables.")
    return ChatGroq(api_key=GROQ_API_KEY, model=MODEL_NAME)


# ---------- Core Retrieval + Generation Pipeline ----------
def run_rag_pipeline(url: str, query: str) -> str:
    """
    Given a YouTube URL and a user query:
      1️⃣ Fetches or loads the transcript
      2️⃣ Loads or builds embeddings
      3️⃣ Retrieves the most relevant chunks
      4️⃣ Uses the LLM to answer the query
    """
    video_id = extract_video_id(url)

    # Step 1: Ensure transcript exists
    transcript_text = load_transcript(video_id)
    if not transcript_text:
        print("[INFO] Transcript not found locally — fetching from YouTube...")
        transcript_text = fetch_transcript(url)

    # Step 2: Load or create embeddings
    vectordb = load_embeddings(video_id)
    if not vectordb:
        print("[INFO] No embeddings found — creating new embeddings...")
        create_embeddings_from_youtube(url)
        vectordb = load_embeddings(video_id)

    if not vectordb:
        raise ValueError("Failed to initialize vector database for this video.")

    # Step 3: Perform retrieval
    retriever = vectordb.as_retriever(search_kwargs={"k": 4})
    relevant_docs = retriever.get_relevant_documents(query)
    context = "\n\n".join([doc.page_content for doc in relevant_docs])

    if not relevant_docs:
        print("[WARN] No relevant chunks retrieved from embeddings.")
        context = "No relevant transcript data found."

    print(f"[INFO] Retrieved {len(relevant_docs)} relevant chunks for context.")

    # Step 4: Define prompt for the LLM
    template = """
    You are a helpful assistant answering questions based on YouTube transcripts.

    Context:
    {context}

    Question:
    {question}

    Answer concisely and accurately based only on the given context.
    """
    prompt = PromptTemplate(
        template=template,
        input_variables=["context", "question"]
    )

    # Step 5: Query LLM
    llm = load_llm()
    formatted_prompt = prompt.format(context=context, question=query)
    response = llm.invoke(formatted_prompt)

    # Step 6: Return clean output
    answer = getattr(response, "content", str(response))
    print("[INFO] Generated response from LLM successfully.")
    return answer

