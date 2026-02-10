
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from src.config import EMBEDDING_MODEL, GOOGLE_API_KEY
from renumics import spotlight
import pandas as pd


#Load and chunk the documents
def load_and_chunk_documents(data_folder="data"):
    print(f"Loading documents from {data_folder}")
    loader = PyPDFDirectoryLoader(data_folder)
    documents = loader.load()

    # Chunk the documents
    text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = text_splitter.split_documents(documents)
    return chunks

def create_vector_store(persist_directory="vector_db"):
    embeddings = GoogleGenerativeAIEmbeddings(model=EMBEDDING_MODEL, google_api_key = GOOGLE_API_KEY)
    vector_store = Chroma(
        persist_directory=persist_directory,
        embedding_function=embeddings
    )
    return vector_store














def test_load_and_chunk_documents():
    chunks = load_and_chunk_documents()
    print(f"Loaded {len(chunks)} chunks")
    print("First chunk: ", chunks[0].page_content)
    print("First chunk metadata: ", chunks[0].metadata)
    print("Number of chunks: ", len(chunks))
    vector_store = create_vector_store(chunks)
    print(f"Vector store created with {vector_store._collection.count()} documents")
    # Extract data from Chroma
    # 1. Fetch data including embeddings
    data = vector_store.get(include=['embeddings', 'documents', 'metadatas'])

    # 2. Create the DataFrame
    # Create the DataFrame safely
    df = pd.DataFrame({
        "id": data["ids"],
        "document": data["documents"],
        "embedding": list(data["embeddings"]),  # Wrapping in list() prevents the ValueError
        "source": [m.get("source", "unknown") for m in data["metadatas"]],
        "page": [m.get("page", 0) for m in data["metadatas"]]
    })

    # 3. Launch Spotlight
    spotlight.show(df)






