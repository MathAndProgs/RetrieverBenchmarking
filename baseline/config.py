"""Configuration for baseline retrieval."""

DOCS_DIR = "ragflow_docs/markdown"
CHROMA_DIR = "./chroma_db"
COLLECTION_NAME = "ragflow_docs"
CHUNK_SIZE = 512
CHUNK_OVERLAP = 30
TOP_K = 3
EMBEDDING_MODEL = "text-embedding-3-small"

