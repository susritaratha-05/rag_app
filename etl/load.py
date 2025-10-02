#etl/pdf_load.py
from langchain_community.document_loaders import PyPDFLoader
from pathlib import Path

def load_pdf():
    """
    Load transformer.pdf from data folder and return documents.
    Path is relative to this file.
    """
    file_path = Path(__file__).parent / "data" / "transformer.pdf"

    if not file_path.exists():
        raise FileNotFoundError(f"PDF not found at {file_path}")

    loader = PyPDFLoader(str(file_path))
    return loader.load()