"""Run complete baseline pipeline."""
import os
from dotenv import load_dotenv

# Load environment variables FIRST
load_dotenv()

import ingest
import evaluate

if __name__ == "__main__":
    if not os.getenv("OPENAI_API_KEY"):
        print("Error: set OPENAI_API_KEY")
        exit(1)
    
    print("Ingesting...")
    ingest.ingest()
    
    print("Evaluating...")
    evaluate.evaluate()
    
    print("Done. Results in tests/data/baseline_results.json")

