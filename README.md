# 🎬 SummarizeYou — YouTube RAG Chatbot  

> 🧠 An AI-powered YouTube assistant that summarizes, answers questions, and chats with any video — directly from YouTube!  

---

## 🚀 Overview  

**SummarizeYou** is a YouTube-integrated chatbot built with a **RAG (Retrieval-Augmented Generation)** architecture.  
It extracts video transcripts, creates embeddings, stores them in a vector database, and lets you chat with the video using advanced LLMs.  

You can use it through a **Chrome Extension** that seamlessly plugs into YouTube, or interact via a **FastAPI backend**.  

---

## 🏗️ Tech Stack  

### 🧩 Backend (FastAPI)
- ⚡ **FastAPI** — lightweight and fast web framework  
- 🧬 **LangChain** — RAG pipeline and embedding management  
- 🧠 **ChromaDB** — local vector store for semantic search  
- 🤗 **Hugging Face** — embeddings and LLMs  
- 🧰 **Groq API / OpenAI Compatible Models** — for answering questions and summarization  
- 🧾 **YouTube Transcript API** — transcript fetching and preprocessing  

### 🌐 Frontend (Chrome Extension)
- 🧩 **Manifest v3**
- 💬 **Popup UI** — to enter video URL or chat directly
- ⚙️ **Background Script** — connects to backend API
- 🎨 **Tailwind-styled popup** for a clean, modern look  

---

## 📁 Project Structure 
youtube-rag-chatbot/
│
├── backend/
│ ├── main.py # FastAPI entry point
│ ├── config.py # Environment variables and app config
│ ├── requirements.txt # Dependencies list
│ ├── .env # API keys (ignored by Git)
│ │
│ ├── routes/
│ │ ├── youtube_routes.py # Endpoints for transcript fetching
│ │ └── chat_routes.py # Endpoints for RAG-based chat
│ │
│ ├── utils/
│ │ ├── youtube_utils.py # Handles fetching and saving YouTube transcripts
│ │ ├── rag_utils.py # Core RAG logic (retrieval + generation)
│ │ ├── embeddings.py # Embedding generation + vector storage setup
│ │ ├── history.py # Handles chat history saving/loading
│ │ └── init.py
│ │
│ ├── data/
│ │ ├── transcripts/ # Stores raw YouTube transcripts
│ │ ├── vectorstore/ # Chroma vector database files
│ │ └── history/ # Stores chat history (per video/session)
│ │
│ ├── venv/ # Virtual environment
│ └── pycache/
│
├── frontend/
│ ├── manifest.json # Chrome extension manifest
│ ├── popup.html # Main popup UI
│ ├── popup.js # Handles API calls to backend
│ ├── background.js # Runs in background for event handling
│ ├── styles.css # Popup styling
│ ├── icon16.png # Extension icon (16x16)
│ ├── icon48.png # Extension icon (48x48)
│ ├── icon128.png # Extension icon (128x128)
│ └── assets/ # Optional assets (logos/UI images)
│
└── README.md

---

## 🚀 Setup Instructions

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/Krishiv1611/SummarizeYou.git
cd SummarizeYou/backend
2️⃣ Create a Virtual Environment
python -m venv venv
venv\Scripts\activate

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Add Environment Variables

Create a .env file inside /backend:

OPENAI_API_KEY=your_api_key_here
HUGGINGFACE_API_KEY=your_api_key_here

5️⃣ Run FastAPI Server
uvicorn main:app --reload


The server starts at 👉 http://127.0.0.1:8000

💻 Load Chrome Extension

Open Chrome → go to chrome://extensions/

Enable Developer Mode

Click Load Unpacked

Select the frontend/ folder

The SummarizeYou icon 🎬 should appear in your toolbar

💡 Features

✅ Summarizes long YouTube videos in seconds
✅ Ask follow-up questions conversationally
✅ Stores chat history per video 🕒
✅ Uses RAG with local vectorstore
✅ Clean, minimal popup interface
✅ Works for any video with captions
✅ Backend powered by FastAPI

🧠 How It Works

Extract Transcript → via youtube-transcript-api

Split Text → using RecursiveCharacterTextSplitter

Embed Chunks → with Sentence Transformers

Store Vectors → in Chroma vectorstore

Retrieve + Generate → RAG combines relevant chunks with LLM response

Save Chat History → stored locally in /data/history/

🧩 Example Usage

Open a YouTube video 🎞️

Click on the SummarizeYou extension icon

Paste or detect the video link

Click Analyze Video

Ask questions like:

“Summarize this video in 3 points”

“What was the main idea at 5:30?”

“List key takeaways”

🔒 Security

.env file is ignored by Git to protect API keys.

Git history cleaned to remove sensitive data ✅

All embeddings, transcripts, and history are stored locally on your machine.

📜 License

This project is licensed under the MIT License — free to use, modify, and distribute.

👨‍💻 Author

Krishiv Arora
📧 Contact: [YourEmail@example.com
]
💼 GitHub: Krishiv1611

