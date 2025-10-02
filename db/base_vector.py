from abc import ABC, abstractmethod
import logging
# from config.settings import
from langchain_community.embeddings import OllamaEmbeddings
from langchain_pinecone import PineconeVectorStore
from langchain_community.vectorstores import Chroma
from pymongo import MongoClient

logger = logging.getLogger(__name__)

class BaseVectorDB(ABC):
    """
    Abstract base class for vector stores.
    """
    @abstractmethod
    def add_documents(self, docs: list[dict]):
        """Add documents into the vector DB."""
        pass

    @abstractmethod
    def similarity_search(self, query: str, k: int = 5) -> list[dict]:
        """Perform similarity search and return top-k documents."""
        pass