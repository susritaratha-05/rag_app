from rag.query_chain import run_query_chain
from rag.query_chain import run_query_chain
from etl.load import load_pdf
from etl.transform import transform_and_ingest
from utils.logger import logger

def main():
    logger.info("Loading PDF...")
    docs = load_pdf()
    logger.info(f"Loaded {len(docs)} pages.")

    logger.info("Starting data ingestion...")
    transform_and_ingest(docs)

    logger.info("Running query chain...")
    query = "What is Transformer?"
    result = run_query_chain(query)
    logger.info(f"Query Result: {result}")

if __name__ == "__main__":
    main()
from utils.logger import logger

def main():
    logger.info("Loading PDF...")
    docs = load_pdf()
    logger.info(f"Loaded {len(docs)} pages.")

    logger.info("Starting data ingestion...")
    transform_and_ingest(docs)

    logger.info("Running query chain...")
    query = "What is Transformer?"
    result = run_query_chain(query)
    logger.info(f"Query Result: {result}")

if __name__ == "__main__":
    main()

