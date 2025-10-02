from langchain_pinecone import PineconeVectorStore
from langchain_ollama import OllamaEmbeddings, OllamaLLM
from langchain.chains import RetrievalQA
import os
from dotenv import load_dotenv
import logging
from pymongo import MongoClient

from etl.extract import data_chunks

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

load_dotenv()

# --- ENV Vars ---
OLLAMA_EMBEDDING_MODEL = os.getenv("OLLAMA_EMBEDDING_MODEL")
pinecone_index_name = os.getenv("PINECONE_INDEX_NAME")
ollama_model = os.getenv("OLLAMA_LLM_MODEL")

mongo_uri = os.getenv("MONGODB_URI")
db_name = os.getenv("MONGODB_DB_NAME")
collection_name = os.getenv("MONGODB_COLLECTION_NAME")
embedding_model = os.getenv("EMBEDDING_MODEL", "embeddinggemma")
base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

# MongoDB client
client = MongoClient(mongo_uri)
collection = client[db_name][collection_name]

# --- Embeddings + VectorStore ---
embeddings = OllamaEmbeddings(model=OLLAMA_EMBEDDING_MODEL)
vectorstore = PineconeVectorStore.from_documents(
    documents=data_chunks,
    embedding=embeddings,
    index_name=pinecone_index_name
)

# --- Retriever ---
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

# --- LLM ---
llm = OllamaLLM(model=ollama_model)

# --- Retrieval-Augmented QA ---
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=retriever,
    return_source_documents=True
)

def run_query_chain(query):
    if not query:
        logger.error("No query provided.")
        return
    docs = vectorstore.similarity_search(query, k=4)
    logger.info(f"Relevant Docs: {docs}")
    result = qa_chain.invoke(query)
    logger.info(f"RAG Result: {result}")
    return result

# Optional: For standalone testing
if __name__ == "__main__":
    run_query_chain("What is Transformer?")
