
# 🎓 Thesis RAG Assistant

> **A personalized AI research partner that "reads" your thesis documents and answers questions with citations.**

This project is a **RAG (Retrieval-Augmented Generation)** application designed for academic writing. Unlike standard AI chatbots, this assistant **cannot** answer questions unless it finds evidence in your uploaded PDFs. It is engineered to prevent hallucinations and provide exact page references for your literature review and methodology.

## ✨ Key Features

* **📄 Document Ingestion:** Automatically splits and indexes your PDF thesis chapters.
* **🔍 Evidence-Based Answers:** Every response is grounded in your local documents.
* **📍 Precision Citations:** The UI expands to show exactly which page and document source the answer came from.
* **🧠 Google Gemini Powered:** Uses `gemini-1.5-flash` for fast, long-context reasoning.
* **🔒 Privacy-First:** Your data stays local in a Chroma vector database; only snippets are sent to the LLM for processing.

---

## 🛠️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/thesis-rag-assistant.git
cd thesis-rag-assistant

```

### 2. Set up a Virtual Environment

It is recommended to use a virtual environment to manage dependencies.

```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate

```

### 3. Install Dependencies

```bash
pip install -r requirements.txt

```

### 4. Configure API Keys

Create a `.env` file in the root directory:

```bash
touch .env

```

Open it and add your Google Gemini API key:

```ini
GOOGLE_API_KEY=AIzaSy...YourActualKey...

```

---

## 🏃‍♂️ Usage Workflow

### Step 1: Add Your Documents

Place your thesis PDF files (chapters, literature, papers) into the `data/` folder.

* *Note: The system recursively reads all PDFs in this folder.*

### Step 2: Build the Knowledge Base (Ingestion)

Run this script **once**. It reads your PDFs, chunks them, and saves the mathematical index to `vector_db/`.

```bash
python ingest.py

```

> *Output: "✅ Success! Your thesis documents are now indexed."*

### Step 3: Launch the Assistant

Start the chat interface.

```bash
streamlit run agent.py

```

Open your browser to `http://localhost:8501`.

---

## 📂 Project Structure

```text
thesis-rag/
├── agent.py               # The Frontend (Streamlit UI)
├── ingest.py              # The Builder (PDF -> Vector DB)
├── data/                  # 📂 DROP YOUR PDFS HERE
├── vector_db/             # 🔒 Local Database (Auto-generated)
├── src/
│   ├── __init__.py        # Exposes functions
│   ├── config.py          # System Prompt & Model Settings
│   ├── generator.py       # Interacts with Gemini API
│   ├── retriever.py       # Interacts with ChromaDB
│   └── rag_engine.py      # PDF Loading & Chunking Logic
├── .env                   # API Keys (GitIgnored)
└── requirements.txt       # Python Libraries

```

## 🧠 How It Works (RAG Pipeline)

1. **Ingestion:** `ingest.py` uses `PyPDFDirectoryLoader` to read your files and `RecursiveCharacterTextSplitter` to break them into 1000-character chunks.
2. **Embedding:** These chunks are converted into vectors using Google's `embedding-001` model and stored locally in ChromaDB.
3. **Retrieval:** When you ask a question in `agent.py`, the system searches the database for the 5 most relevant chunks.
4. **Generation:** These chunks are pasted into a strict **System Prompt** (in `src/config.py`) that forces Gemini to answer *only* using that context.

