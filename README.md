# 📄 PDF RAG Chatbot

## 🚀 Project Overview

The **PDF RAG Chatbot** is an AI-powered application that allows users to ask questions and get answers based on information retrieved from PDF documents.

It uses **Retrieval-Augmented Generation (RAG)** to retrieve relevant information and generate context-based answers using an AI language model.

The application uses Streamlit to provide a simple and interactive user interface.

## 🎯 Project Objectives

- Retrieve relevant information from PDF documents.
- Generate answers using AI.
- Reduce manual searching through large PDF files.
- Provide a simple chatbot interface.
- Understand and implement Retrieval-Augmented Generation (RAG).

## 🛠️ Technologies Used

- Python
- Streamlit
- OpenAI API
- LangChain
- ChromaDB
- PyPDF
- Python-dotenv

## 📂 Project Structure

```text
PDF_CHATBOT_RAG/
│
├── app.py                 # Streamlit user interface
├── rag.py                 # RAG pipeline and question answering
├── .env                   # API key configuration
├── requirements.txt       # Project dependencies
├── data/                  # PDF documents
├── chroma_db/             # Vector database (if configured)
├── venv/                  # Python virtual environment
└── README.md              # Project documentation
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd pdf_chatbot_rag-main
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

If requirements.txt is not available, install the dependencies:

```bash
pip install streamlit python-dotenv openai langchain chromadb pypdf
```

### 6. Configure API Key

Create a `.env` file in the root directory.

Add your OpenAI API key:

```env
OPENAI_API_KEY=your_openai_api_key
```

**Important:** Never upload your `.env` file or API keys to GitHub.

### 7. Run the Application

```bash
streamlit run app.py
```

### 8. Open in Browser

```text
http://localhost:8501
```

## 🔄 How RAG Works

The Retrieval-Augmented Generation process consists of the following steps:

1. **Document Loading:** Read PDF documents.
2. **Text Extraction:** Extract text from PDF files.
3. **Text Splitting:** Divide the extracted text into smaller chunks.
4. **Embeddings:** Convert text chunks into numerical vectors.
5. **Vector Storage:** Store embeddings in a vector database.
6. **Retrieval:** Retrieve relevant chunks based on the user's question.
7. **Generation:** Use an AI language model to generate an answer.

## 💡 Key Features

- AI-powered question answering.
- Retrieval-Augmented Generation architecture.
- Streamlit-based chatbot interface.
- OpenAI API integration.
- Context-based response generation.

## 📌 Future Enhancements

- Add PDF upload functionality.
- Support multiple PDF documents.
- Add chat history.
- Improve document retrieval accuracy.
- Add source citations for generated answers.
- Develop a more advanced chatbot interface.
- Deploy the application online.

## 🎓 Learning Outcomes

Through this project, I explored:

- Python application development.
- Generative AI integration.
- Retrieval-Augmented Generation (RAG).
- Vector databases and embeddings.
- Large Language Models (LLMs).
- Building AI applications using Streamlit.

## 👨‍💻 Author

**Shivarathri Amarnath**

GitHub: https://github.com/shivarathriamarnath

---

⭐ If you find this project useful, feel free to explore the repository!
