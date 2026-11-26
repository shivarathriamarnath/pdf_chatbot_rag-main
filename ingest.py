import sys
from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from utils.embedding import get_embedding_model


BASE_DIR = Path(__file__).resolve().parent

# PDF to index. Default: sample.pdf next to this file.
# Or pass your own:  python ingest.py path/to/your.pdf
PDF_PATH = Path(sys.argv[1]) if len(sys.argv) > 1 else BASE_DIR / "sample.pdf"

# Vector database location
DB_PATH = BASE_DIR / "db"


def create_vector_db():

    print(f"Loading PDF: {PDF_PATH}")

    loader = PyPDFLoader(str(PDF_PATH))
    documents = loader.load()

    print("Splitting text into chunks...")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(documents)

    print(f"Created {len(chunks)} chunks")

    print("Creating embeddings...")

    embeddings = get_embedding_model()

    vector_db = FAISS.from_documents(
        chunks,
        embeddings
    )

    print("Saving FAISS database...")

    vector_db.save_local(str(DB_PATH))

    print("Vector database created successfully!")


if __name__ == "__main__":
    create_vector_db()
