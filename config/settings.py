import os
from dotenv import load_dotenv

load_dotenv()
# Choose which vector DB to use: "mongodb", "pinecone", or "chroma"pinecone
VECTORDB_TYPE= os.getenv("VECTORDB_TYPE", "pinecone")  # default = settings
    # === Ollama configs ===
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434")
OLLAMA_LLM_MODEL = os.getenv("OLLAMA_LLM_MODEL", "phi3:latest")
OLLAMA_EMBEDDING_MODEL = os.getenv("OLLAMA_EMBEDDING_MODEL", "embeddinggemma:latest")

    # === Pinecone configs ===
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
PINECONE_INDEX_NAME = os.getenv("PINECONE_INDEX_NAME")
PINECONE_REGION = os.getenv("PINECONE_REGION", "us-east-1")

    # === MongoDB configs ===
MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017/")
MONGODB_DB_NAME = os.getenv("MONGODB_DB_NAME", "ragdb")
MONGODB_COLLECTION_NAME = os.getenv("MONGODB_COLLECTION_NAME", "documents")

# === Chroma configs ===
CHROMA_COLLECTION_NAME = os.getenv("CHROMA_COLLECTION_NAME", "transformer")
CHROMA_PERSIST_DIRECTORY = os.getenv("CHROMA_PERSIST_DIRECTORY", "./chroma_db")