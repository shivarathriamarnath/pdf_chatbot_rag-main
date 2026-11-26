# PDF RAG Chatbot

Ask questions about a PDF. Built with Streamlit, LangChain, FAISS and Google Gemini.

## Setup

```bash
python -m venv venv
venv\Scripts\activate          # Windows  (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add your key from https://aistudio.google.com/apikey:

```
GOOGLE_API_KEY=your_key_here
```

## Run

```bash
streamlit run app.py
```

A ready-made index of `sample.pdf` is included in `db/`. To index your own PDF:

```bash
python ingest.py path/to/your.pdf
```

## Project structure

| File | Purpose |
|---|---|
| `app.py` | Streamlit chat UI |
| `rag.py` | Retrieval + Gemini answer generation |
| `ingest.py` | Builds the FAISS index from a PDF |
| `utils/embedding.py` | Gemini embedding model setup |
| `db/` | Saved FAISS index |
