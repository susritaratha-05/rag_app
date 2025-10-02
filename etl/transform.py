import os
from pymongo import MongoClient
from langchain_community.embeddings import OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

# import your config and logger
from config.settings import VECTORDB_TYPE, OLLAMA_EMBEDDING_MODEL, MONGODB_URI, MONGODB_DB_NAME, MONGODB_COLLECTION_NAME, PINECONE_API_KEY, PINECONE_INDEX_NAME, PINECONE_REGION
from utils.logger import logger
from pinecone import Pinecone, ServerlessSpec


def transform_and_ingest(docs):
    # Get DB type from settings
    vector_db = VECTORDB_TYPE.lower()

    # Use embedding model from settings
    embedding_model_name = OLLAMA_EMBEDDING_MODEL
    embeddings = OllamaEmbeddings(model=embedding_model_name)

    # Split docs passed from main
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = text_splitter.split_documents(docs)
    logger.info(f"Split into {len(chunks)} chunks")

    if vector_db == "mongodb":
        client = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=5000)
        db_name = MONGODB_DB_NAME
        collection_name = MONGODB_COLLECTION_NAME
        my_collection = client[db_name][collection_name]

        # Optional: clear old records
        my_collection.delete_many({})

        records = []
        for chunk in chunks:
            vectors = embeddings.embed_documents([chunk.page_content])
            embedding_vector = vectors[0]  # take first since we pass one text
            record = {
                "text": chunk.page_content,
                "metadata": chunk.metadata,
                "embedding": embedding_vector
            }
            records.append(record)

        my_collection.insert_many(records, ordered=False)
        logger.info(f"Inserted {len(records)} documents with embeddings into MongoDB")
    elif vector_db == "pinecone":
        pc = Pinecone(api_key=PINECONE_API_KEY)

        # Create index if not exists
        if not pc.has_index(PINECONE_INDEX_NAME):
            pc.create_index(
                name=PINECONE_INDEX_NAME,
                dimension=len(embeddings.embed_query("test")),
                metric="cosine",
                spec=ServerlessSpec(cloud="aws", region=PINECONE_REGION)  
            )
            logger.info(f"Created Pinecone index: {PINECONE_INDEX_NAME}")

        index = pc.Index(PINECONE_INDEX_NAME)

    else:
        logger.error(f"Unknown VECTOR_DB '{vector_db}'. Please set VECTOR_DB properly.")
        raise ValueError(f"Unknown VECTOR_DB '{vector_db}'.")