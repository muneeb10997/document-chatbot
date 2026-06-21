from dotenv import load_dotenv
import os

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS


# Load environment variables
load_dotenv()

# Validate API Key
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError(
        "GOOGLE_API_KEY not found in .env file"
    )

# PDF Path
PDF_PATH = "docs/Muneeb_Ur_Rehman_Resume.pdf"

if not os.path.exists(PDF_PATH):
    raise FileNotFoundError(
        f"File not found: {PDF_PATH}"
    )

print("Loading PDF...")

# Load PDF
loader = PyPDFLoader(PDF_PATH)
documents = loader.load()

print(f"Loaded {len(documents)} pages")

# Split Text
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = text_splitter.split_documents(
    documents
)

print(f"Created {len(chunks)} chunks")

# Embeddings
print("Generating embeddings...")

embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)

# Create Vector Store
vector_store = FAISS.from_documents(
    chunks,
    embeddings
)

# Save Locally
vector_store.save_local(
    "vector_db"
)

print("Vector database saved successfully")