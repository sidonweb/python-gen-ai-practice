from dotenv import load_dotenv
load_dotenv()
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore


pdf_path = Path(__file__).parent / "nodejs.pdf"

# Step 1: Load the PDF document

loader = PyPDFLoader(str(pdf_path))
docs = loader.load()

# Step 2: Split the document into smaller chunks

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=400,
)

chunks = text_splitter.split_documents(documents = docs)

# Step 3: Vector Embedding and Store in Vector Database (e.g., FAISS, Pinecone, etc.)

embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-small"
)

vector_store = QdrantVectorStore.from_documents(
    documents=chunks,
    embedding=embedding_model,
    url= "localhost:6333",
    collection_name="nodejs-docs"
)
