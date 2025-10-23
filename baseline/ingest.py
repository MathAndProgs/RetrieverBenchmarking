"""Load documents into ChromaDB."""
import os
from pathlib import Path
from dotenv import load_dotenv
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex, StorageContext, Settings
from llama_index.core.node_parser import SentenceSplitter
from llama_index.embeddings.openai import OpenAIEmbedding
from llama_index.vector_stores.chroma import ChromaVectorStore
import chromadb
import config

# Load environment variables
load_dotenv()


def load_documents():
    """Load markdown documents."""
    reader = SimpleDirectoryReader(
        input_dir=config.DOCS_DIR,
        recursive=True,
        required_exts=[".md"]
    )
    return reader.load_data()


def create_vector_store():
    """Create or load ChromaDB vector store."""
    client = chromadb.PersistentClient(path=config.CHROMA_DIR)
    
    try:
        collection = client.get_collection(config.COLLECTION_NAME)
    except:
        collection = client.create_collection(config.COLLECTION_NAME)
    
    return ChromaVectorStore(chroma_collection=collection)


def ingest():
    """Main ingestion function."""
    # Setup
    Settings.embed_model = OpenAIEmbedding(model=config.EMBEDDING_MODEL)
    splitter = SentenceSplitter(
        chunk_size=config.CHUNK_SIZE,
        chunk_overlap=config.CHUNK_OVERLAP
    )
    
    # Load and process
    docs = load_documents()
    nodes = splitter.get_nodes_from_documents(docs)
    
    # Create index
    vector_store = create_vector_store()
    storage_context = StorageContext.from_defaults(vector_store=vector_store)
    index = VectorStoreIndex(nodes, storage_context=storage_context)
    
    return index


if __name__ == "__main__":
    if not os.getenv("OPENAI_API_KEY"):
        print("Error: OPENAI_API_KEY not set")
        exit(1)
    
    ingest()
    print(f"Ingested documents to {config.CHROMA_DIR}")

