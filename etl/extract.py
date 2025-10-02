import os, logging
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

logger = logging.getLogger(__name__)

data_chunks = []

def load_and_split_pdf(file_path="etl/data/transformer.pdf", chunk_size=1000, chunk_overlap=200):
    loader = PyPDFLoader(os.path.abspath(file_path))
    docs = loader.load()
    logger.info(f"Loaded {len(docs)} pages")
    splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    chunks = splitter.split_documents(docs)
    logger.info(f"Split into {len(chunks)} chunks")
    return chunks

data_chunks = load_and_split_pdf()