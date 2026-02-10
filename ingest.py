# ingest.py
from src.loader import load_and_chunk_documents, create_vector_store

def main():
    # 1. Load PDFs
    chunks = load_and_chunk_documents("data")
    
    # 2. Get the Vector Store
    vector_store = create_vector_store("data/vector_db")
    
    # 3. Add documents to the DB
    print("Adding chunks to Vector Database (this may take a moment)...")
    vector_store.add_documents(chunks)
    print("✅ Success! Your thesis documents are now indexed.")

if __name__ == "__main__":
    main()