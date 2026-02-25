import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Document processing
    DOCUMENTS_DIR = "documents"
    CHUNK_SIZE = 500
    CHUNK_OVERLAP = 200
    
    # Embedding model
    EMBEDDING_MODEL = "text-embedding-3-small"
    
    # Vector store
    VECTOR_STORE_PATH = "./vector_store"
    
    # LLM Configuration
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    MODEL_NAME = "gpt-4.1-nano"
    