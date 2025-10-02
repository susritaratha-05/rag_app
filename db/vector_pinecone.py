import os
from config.settings import PINECONE_API_KEY,PINECONE_INDEX_NAME,PINECONE_REGION
from langchain_pinecone import PineconeVectorStore
from langchain_ollama import OllamaEmbeddings
from pinecone import Pinecone, ServerlessSpec
from db.base_vector import BaseVectorDB
import logging
class PineconeVectorDB(BaseVectorDB):
    def __init__(self,PINECONE_API_KEY,PINECONE_REGION,PINECONE_INDEX_NAME):
        self.api_key = PINECONE_API_KEY
        self.environment = PINECONE_REGION
        self.index_name = PINECONE_INDEX_NAME

        # Initialize Pinecone
        Pinecone.init(api_key=self.api_key, environment=self.environment)
        self.index = Pinecone.Index(self.index_name)