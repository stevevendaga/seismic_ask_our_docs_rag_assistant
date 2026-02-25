from typing import List
from openai import OpenAI
from prompt import RAG_PROMPT
from config import Config
from document_processor import DocumentProcessor
from vector_store import VectorStoreManager


class RAPipeline:
    def __init__(self):
        # Initialize components
        self.doc_processor = DocumentProcessor()
        self.vector_store_manager = VectorStoreManager()
        self.prompt_template = RAG_PROMPT
        
        # Initialize the OpenAI client
        if Config.OPENAI_API_KEY:
            self.client = OpenAI(api_key=Config.OPENAI_API_KEY)
            self.model = Config.MODEL_NAME
        else:
            raise ValueError("OpenAI API key not found. Please set OPENAI_API_KEY in your environment variables.")
    
    def setup_rag_system(self):
        """Initialize the RAG system by loading and processing documents."""
        print("Loading documents...")
        documents = self.doc_processor.load_documents()
        
        print("Chunking documents...")
        chunks = self.doc_processor.chunk_documents(documents)
        
        print("Creating vector store...")
        self.vector_store_manager.create_vector_store(chunks)
        
        print("RAG system setup complete!")
    
    def get_answer(self, question: str) -> str:
        """Answer a question using the RAG approach."""
        # Retrieve relevant documents
        relevant_docs = self.vector_store_manager.similarity_search(question)
        
        # Format the context from retrieved documents
        context = "\n\n".join([
            f"Source: {doc.metadata.get('original_source', 'Unknown')}\n{doc.page_content}"
            for doc in relevant_docs
        ])
        
        # Format the prompt with context and question
        formatted_prompt = self.prompt_template.format(context=context, question=question)
        
        # Generate the answer using the OpenAI API
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "user", "content": formatted_prompt}
            ],
            temperature=0
        )
        
        return response.choices[0].message.content
    
    def process_query(self, question: str) -> str:
        """Process a query and return the answer with proper source citations."""
        try:
            answer = self.get_answer(question)
            return answer
        except Exception as e:
            return f"Error processing your request: {str(e)}"