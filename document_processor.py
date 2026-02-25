import os
import glob
from typing import List
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from config import Config


class DocumentProcessor:
    def __init__(self):
        self.chunk_size = Config.CHUNK_SIZE
        self.chunk_overlap = Config.CHUNK_OVERLAP
        
    def load_documents(self) -> List[Document]:
        """Load markdown documents from the specified directory."""
        documents = []
        
        # Get all markdown files from the documents directory
        md_files = glob.glob(os.path.join(Config.DOCUMENTS_DIR, "*.md"))
        
        for file_path in md_files:
            with open(file_path, 'r', encoding='utf-8') as file:
                content = file.read()
                
            # Create a LangChain document with metadata
            doc = Document(
                page_content=content,
                metadata={
                    "source": os.path.basename(file_path),
                    "file_path": file_path
                }
            )
            documents.append(doc)
            
        return documents
    
    def chunk_documents(self, documents: List[Document]) -> List[Document]:
        """Split documents into smaller chunks."""
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=self.chunk_size,
            chunk_overlap=self.chunk_overlap,
            length_function=len,
            separators=["\n\n", "\n", " ", ""]
        )
        
        chunks = []
        for doc in documents:
            split_docs = text_splitter.split_documents([doc])
            for split_doc in split_docs:
                # Add the original source to the chunk metadata
                split_doc.metadata["original_source"] = doc.metadata["source"]
            chunks.extend(split_docs)
            
        return chunks