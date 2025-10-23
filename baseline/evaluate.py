"""Run baseline evaluation."""
import os
import sys
import json
from pathlib import Path
from dotenv import load_dotenv
from llama_index.core import VectorStoreIndex, Settings, StorageContext
from llama_index.embeddings.openai import OpenAIEmbedding
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.core.retrievers import VectorIndexRetriever
import chromadb
import config

# Load environment variables
load_dotenv()

sys.path.append(str(Path(__file__).parent.parent))
from metrics import flex_bench


def get_index():
    """Load existing index."""
    Settings.embed_model = OpenAIEmbedding(model=config.EMBEDDING_MODEL)
    client = chromadb.PersistentClient(path=config.CHROMA_DIR)
    collection = client.get_collection(config.COLLECTION_NAME)
    vector_store = ChromaVectorStore(chroma_collection=collection)
    storage_context = StorageContext.from_defaults(vector_store=vector_store)
    return VectorStoreIndex.from_vector_store(vector_store, storage_context=storage_context)


def retrieve(query, retriever):
    """Retrieve chunks for query."""
    nodes = retriever.retrieve(query)
    return [node.text for node in nodes]


def evaluate():
    """Run evaluation."""
    # Load data
    with open("tests/data/ragflow_retrieval_dataset.json") as f:
        data = json.load(f)
    
    # Setup retriever
    index = get_index()
    retriever = VectorIndexRetriever(index=index, similarity_top_k=config.TOP_K)
    
    # Prepare data for metrics
    eval_data = []
    for item in data:
        chunks = retrieve(item["query"], retriever)
        eval_data.append({
            "query": item["query"],
            "golden_spans": item["golden_spans"],
            "retrieve_results": chunks
        })
    
    # Calculate metrics
    flex_score = flex_bench(eval_data)
    
    # Save results
    output = {
        "total_queries": len(eval_data),
        "flexible_score": flex_score,
        "flexible_rate": flex_score / len(eval_data),
        "results": eval_data
    }
    
    with open("tests/data/baseline_results.json", "w") as f:
        json.dump(output, f, indent=2)
    
    print(f"Flexible: {output['flexible_rate']:.3f} ({flex_score}/{len(eval_data)})")


if __name__ == "__main__":
    if not os.getenv("OPENAI_API_KEY"):
        print("Error: OPENAI_API_KEY not set")
        exit(1)
    
    evaluate()

