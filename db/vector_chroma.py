import logging
from vector_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from db.base_vector import BaseVectorDB

logger = logging.getLogger(__name__)

class ChromaVectorDB(BaseVectorDB):
    def __init__(self, persist_dir="chroma_db"):
        self.persist_dir = persist_dir

    def get_store(self):
        embeddings = OllamaEmbeddings(model="nomic-embed-text")
        return Chroma(embedding_function=embeddings, persist_directory=self.persist_dir)