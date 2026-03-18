# 🎥 YouTube Assistant (RAG-based QA System)

## 🚀 Overview

This project is an AI-powered YouTube assistant that allows users to ask questions about any YouTube video. It extracts the transcript, processes it, and generates context-aware answers using a Retrieval-Augmented Generation (RAG) pipeline.

---

## 🧠 How It Works

1. **Video Input**
   User provides a YouTube URL.

2. **Transcript Extraction**
   The video transcript is loaded using LangChain's YouTube loader.

3. **Text Splitting**
   The transcript is split into smaller chunks for better processing.

4. **Embeddings Generation**
   Each chunk is converted into vector embeddings using HuggingFace models.

5. **Vector Storage (FAISS)**
   The embeddings are stored in a FAISS vector database.

6. **Query Processing**
   - User asks a question
   - The query is converted into embeddings
   - Relevant chunks are retrieved using similarity search

7. **Answer Generation (LLM)**
   Retrieved context is passed to a Groq-hosted LLM to generate a final answer.

---

## 🏗️ Tech Stack

- **Frontend:** Streamlit
- **Backend:** Python
- **LLM:** Groq (LLaMA 3.1)
- **Embeddings:** HuggingFace (`sentence-transformers`)
- **Vector DB:** FAISS
- **Framework:** LangChain

---

## 📂 Project Structure

```
.
├── main.py                 # Streamlit UI
├── langchain_helper.py     # Core RAG logic
├── requirements.txt
├── .env                    # API keys
└── README.md
```

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```
git clone <your-repo-url>
cd <project-folder>
```

### 2. Create virtual environment

```
python -m venv venv
source venv/bin/activate   # Mac/Linux
```

### 3. Install dependencies

```
pip install -r requirements.txt
```

### 4. Add environment variables

Create a `.env` file:

```
GROQ_API_KEY=your_api_key_here
```

---

## ▶️ Run the App

```
python -m streamlit run main.py
```

---

## 💡 Features

- Ask questions about any YouTube video
- Context-aware answers using transcript
- No OpenAI dependency (fully free pipeline)
- Fast inference using Groq
- Clean and simple UI

---

## ⚠️ Limitations

- Depends on availability of YouTube transcripts
- Accuracy depends on chunking and embedding quality
- Large videos may take longer to process

---

## 📌 Future Improvements

- Chat history / conversational memory
- Support for multiple videos
- Better UI (chat-style interface)
- Caching embeddings for faster reuse

---

## 🧪 Example Use Cases

- Learning from tutorials
- Summarizing lectures
- Extracting key insights from talks
- Debugging coding videos

---

## 📜 License

This project is for educational purposes.
