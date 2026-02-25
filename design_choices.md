
# Design Choices for "Ask Our Docs" RAG Implementation

## Libraries Choice

### LangChain
- **Why chosen**: Provides a comprehensive framework for building RAG applications with pre-built components for document loading, text splitting, embedding, and prompt management
- **Benefits**: 
  - Simplified integration between different components
  - Built-in support for various LLM providers
  - Ready-made tools for vector stores and retrieval
  - Extensive documentation and community support

### OpenAI API
- **Why chosen**: Reliable, well-documented API with high-quality language models suitable for question answering
- **Benefits**: Consistent performance and good handling of context-aware queries

## Embedding Model

### OpenAI Embeddings (text-embedding-3-small)
- **Why chosen**: Specified in [config.py] as [Config.EMBEDDING_MODEL]
- **Benefits**: 
  - High-dimensional semantic representations
  - Well-suited for similarity search tasks
  - Good balance between performance and cost compared to other OpenAI embedding models
  - Proven effectiveness for document retrieval scenarios

## Document Chunking Strategy

### Recursive Character Text Splitter
- **Why chosen**: Preserves semantic coherence while maintaining clean text boundaries
- **Implementation details** (from [config.py]:
  - **Chunk Size**: 500 characters (via [Config.CHUNK_SIZE]
  - **Overlap**: 200 characters (via [Config.CHUNK_OVERLAP]
  - **Separators**: ["\n\n", "\n", " ", ""] - prioritizes breaking at paragraph, sentence, and word boundaries (from [document_processor.py]
- **Benefits**: Prevents cutting through important semantic units while allowing some overlap to preserve context across chunks

## Prompt Engineering

### RAG Template Design
- **Core principle**: Strictly constrain responses to provided context only
- **Key elements** (from [prompt.py]:
  - Clear instruction to use ONLY provided context
  - Explicit statement to respond with "I cannot find this information in the provided documentation" when answer isn't available
  - Requirement for source citations in format `[filename.md]`
  - Structured template with separate sections for context and question
- **Benefits**: Prevents hallucinations and ensures all answers are properly sourced

## Vector Storage and Retrieval
### ChromaDB
- **Why chosen**: Lightweight, persistent vector database that works well for local RAG implementations
- **Implementation**: Managed through [VectorStoreManager] class (inferred from [rag_pipeline.py]
- **Benefits**: 
  - No need for external dependencies or cloud services
  - Persistent storage between sessions
  - Efficient similarity search capabilities
  - Good performance for small to medium document collections
## Source Citation System

### Metadata Preservation
- **Implementation**: Maintains original document filenames in chunk metadata during the chunking process in [document_processor.py]
- **Citation format**: Uses standardized `[filename.md]` format as required by the prompt template
- **Benefits**: Enables accurate attribution and allows users to verify information sources

## Configuration Management

### External Configuration
- **Approach**: Centralized configuration via [Config] class with environment variable loading
- **Benefits**: Easy adjustment of parameters like chunk size, overlap, and model names without code changes
- **Security**: API keys loaded from environment variables via [dotenv]
- **Maintainability**: Separates configuration from logic, making the system easier to modify and deploy

## Architecture Pattern

### Modular Design
- **Components**: Separate classes for document processing ([DocumentProcessor], and RAG pipeline ([RAPipeline]
- **Benefits**: Clear separation of concerns, improved testability, and easier maintenance

## User Interface

### Rich Console Interface
- **Implementation**: Uses [rich]library for enhanced terminal output in [main.py]
- **Benefits**: Better user experience with colored output and formatted text

## Error Handling

### Fallback Mechanisms
- **Implementation**: Includes checks for existing vector store in [main.py]and exception handling in [rag_pipeline.py]
- **Approach**: Creates new vector store if none exists, graceful error handling for API calls
- **Benefits**: More robust application that handles missing resources gracefully