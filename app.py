from flask import Flask, jsonify, request
from etl.transform import transform_and_ingest
from pinecone import Pinecone
from langchain_community.embeddings import OllamaEmbeddings

app = Flask(__name__)
# app.py
from flask import Flask, request, jsonify
import logging
from rag.query_chain import run_query_chain  # tera existing function
from etl.extract import data_chunks  # optional if you want ETL trigger
from etl.transform import transform_and_ingest  # optional ETL trigger

app = Flask(__name__)

# Logger setup
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# -----------------------------
# Health Check
# -----------------------------
@app.route("/", methods=["get"])
def home():
    return "Flask API for ETL + Pinecone RAG is running"

# -----------------------------
# Trigger ETL (optional)
# -----------------------------
@app.route("/run_etl", methods=["POST","GET"])
def run_etl():
    try:
        result = transform_and_ingest(data_chunks)  # pass your data
        return jsonify(result)
    except Exception as e:
        logger.error(f"ETL failed: {e}")
        return jsonify({"error": str(e)}), 500

# -----------------------------
# Query RAG (POST)

@app.route("/query", methods=["POST"])
def query_rag():
    try:
        data = request.get_json()
        query = data.get("query")
        if not query:
            return jsonify({"error": "No query provided"}), 400

        result = run_query_chain(query)
        return jsonify({"query": query, "result": result})
    except Exception as e:
        logger.error(f"Query failed: {e}")
        return jsonify({"error": str(e)}), 500


# Run Flask
# 
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
