from typing import List
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document
from config import Config
import os


class VectorStoreManager:
    def __init__(self):
        self.embedding_model = Config.EMBEDDING_MODEL
        self.vector_store_path = Config.VECTOR_STORE_PATH
        self.collection_name = "seismic_docs_collection"
        self.embeddings = OpenAIEmbeddings(model=self.embedding_model)
        self.vector_store = None
    
    def create_vector_store(self, documents: List[Document]):
        """Create a vector store from documents."""
        self.vector_store = Chroma.from_documents(
            documents=documents,
            embedding=self.embeddings,
            persist_directory=self.vector_store_path,
            collection_name=self.collection_name
        )
        
        # Chroma automatically persists when created with persist_directory
        print(f"Vector store created and persisted at {self.vector_store_path}")
        
    def load_vector_store(self):
        """Load an existing vector store."""
        if not os.path.exists(self.vector_store_path):
            raise FileNotFoundError(f"Vector store does not exist at {self.vector_store_path}. Please create it first.")
        
        # Load Chroma vector store
        self.vector_store = Chroma(
            persist_directory=self.vector_store_path,
            embedding_function=self.embeddings,
            collection_name=self.collection_name
        )
        print(f"Vector store loaded from {self.vector_store_path}")
    
    def similarity_search(self, query: str, k: int = 4) -> List[Document]:
        """Perform similarity search in the vector store."""
        if self.vector_store is None:
            self.load_vector_store()
        
        return self.vector_store.similarity_search(query, k=k)
    
    def delete_vector_store(self):
        """Delete the existing vector store."""
        import shutil
        if os.path.exists(self.vector_store_path):
            shutil.rmtree(self.vector_store_path)
            print(f"Vector store at {self.vector_store_path} deleted")