# src/retriever.py
import os
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from src.config import GOOGLE_API_KEY, EMBEDDING_MODEL

def get_vector_store():
    """
    Reconnects to the existing vector database on your disk.
    """
    if not os.path.exists("data/vector_db"):
        raise FileNotFoundError("vector_db directory not found. Please run ingest.py first.")

    embeddings = GoogleGenerativeAIEmbeddings(
        model=EMBEDDING_MODEL, 
        google_api_key=GOOGLE_API_KEY
    )
    
    # Load the persisted database
    vector_store = Chroma(
        persist_directory="data/vector_db",
        embedding_function=embeddings
    )
    return vector_store

def get_relevant_context(query, k=5):
    """
    Performs the search.
    Args:
        query (str): The user's question.
        k (int): Number of chunks to retrieve (default 5).
    Returns:
        context_text (str): Combined text of all found chunks.
        source_docs (list): The raw document objects (for showing citations).
    """
    db = get_vector_store()
    
    # Search for the most similar chunks
    results = db.similarity_search(query, k=k)
    
    # Combine the text from all results into one big string
    context_text = "\n\n---\n\n".join([doc.page_content for doc in results])
    
    return context_text, results