import logging
from config.settings import (
    VECTORDB_TYPE,
    PINECONE_API_KEY, PINECONE_REGION, PINECONE_INDEX_NAME,
    MONGODB_URI, MONGODB_DB_NAME, MONGODB_COLLECTION_NAME
)
from db.vector_mongo import MongoVectorDB
from db.vector_pinecone import PineconeVectorDB
from db.vector_chroma import ChromaVectorDB

logger = logging.getLogger(__name__)

def get_vector_store():
    vector_db = VECTORDB_TYPE.lower()

    if vector_db == "mongodb":
        store = MongoVectorDB(MONGODB_URI, MONGODB_DB_NAME, MONGODB_COLLECTION_NAME)
    elif vector_db == "pinecone":
        store = PineconeVectorDB(PINECONE_API_KEY, PINECONE_REGION, PINECONE_INDEX_NAME)
    elif vector_db == "chroma":
        store = ChromaVectorDB()
    else:
        logger.error(f"Unknown VECTOR_DB '{vector_db}'")
        raise ValueError(f"Unknown VECTOR_DB '{vector_db}'")

    return store.get_store()