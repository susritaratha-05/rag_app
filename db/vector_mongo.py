import logging
from pymongo import MongoClient
from langchain_ollama import OllamaEmbeddings
from db.base_vector import BaseVectorDB

logger = logging.getLogger(__name__)

class MongoVectorDB(BaseVectorDB):
    def __init__(self, uri, db_name, collection_name):
        self.uri = uri
        self.db_name = db_name
        self.collection_name = collection_name

    def get_store(self):
        client = MongoClient(self.uri)
        db = client[self.db_name]
        collection = db[self.collection_name]
        embeddings = OllamaEmbeddings(model="nomic-embed-text")
        
        return {"collection": collection, "embeddings": embeddings}