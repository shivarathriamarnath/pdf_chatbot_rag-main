import os
from dotenv import load_dotenv

from langchain_community.vectorstores import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI

from utils.embedding import get_embedding_model

# --------------------------------------------------
# Load Environment Variables
# --------------------------------------------------
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "GOOGLE_API_KEY not found in .env file."
    )

os.environ["GOOGLE_API_KEY"] = api_key

DB_PATH = "db"


# --------------------------------------------------
# Load Retriever + LLM
# --------------------------------------------------
def get_rag_chain():

    embeddings = get_embedding_model()

    vector_db = FAISS.load_local(
        DB_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )

    retriever = vector_db.as_retriever(
        search_kwargs={"k": 3}
    )

    llm = ChatGoogleGenerativeAI(
        model="gemini-3.6-flash",
        google_api_key=api_key,
        temperature=0.3,
    )

    return retriever, llm


# --------------------------------------------------
# Convert Gemini response to plain text
# --------------------------------------------------
def extract_text(response):

    # Preferred method
    if hasattr(response, "text") and response.text:
        return response.text

    # String response
    if isinstance(response.content, str):
        return response.content

    # List response (Gemini 3.x)
    if isinstance(response.content, list):

        answer = ""

        for block in response.content:

            if isinstance(block, dict):

                if block.get("type") == "text":
                    answer += block.get("text", "")

            elif hasattr(block, "text"):
                answer += block.text

        return answer.strip()

    return str(response.content)


# --------------------------------------------------
# Ask Question
# --------------------------------------------------
def ask_question(question):

    retriever, llm = get_rag_chain()

    docs = retriever.invoke(question)

    context = "\n\n".join(
        doc.page_content for doc in docs
    )

    prompt = f"""
You are an AI assistant.

Answer ONLY using the context below.

If the answer is not present in the context, reply:

I couldn't find that information in the uploaded PDF.

------------------------
Context:
{context}
------------------------

Question:
{question}

Answer:
"""

    response = llm.invoke(prompt)

    return extract_text(response)