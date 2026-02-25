# Ask Our Docs - RAG Assistant

A Retrieval-Augmented Generation (RAG) powered Q&A bot that helps engineers find information within technical documentation by answering questions based only on provided documents.

## Features

- Loads and processes markdown documentation files
- Splits documents into semantic chunks for better retrieval
- Uses vector embeddings for efficient similarity search
- Answers questions with context from documents
- Provides source citations for all answers
- Prevents hallucinations by strictly using provided context

## Prerequisites

- Python 3.8 or higher
- An OpenAI API key

## Installation

1. Create a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

2. Install the required packages:
```bash
pip install -r requirements.txt
```

3. Set up your environment variables:
   - Create a `.env` file in the project root directory
   - Add your OpenAI API key:
```
OPENAI_API_KEY=your_openai_api_key_here
```

4. Place your markdown documentation files in the `documents/` folder.

## Configuration

The application can be configured via the [config.py] file:

- [DOCUMENTS_DIR]: Directory containing markdown files (default: "documents")
- [CHUNK_SIZE]: Size of text chunks (default: 500)
- [CHUNK_OVERLAP]: Overlap between chunks (default: 200)
- [EMBEDDING_MODEL]: OpenAI embedding model (default: "text-embedding-3-small")
- [VECTOR_STORE_PATH]: Path to save/load vector store (default: "./vector_store")
- [MODEL_NAME]: OpenAI model for generating answers (default: "gpt-4.1-nano")

## Usage

Run the application:
```bash
python main.py
```

The first time you run the application, it will:
1. Load documents from the `documents/` folder
2. Process and chunk the documents
3. Create a vector store for efficient retrieval

On subsequent runs, it will load the existing vector store if available.

Follow the prompts to ask questions about your documentation. Type `quit` or `exit` to stop the application.

## How It Works

1. **Document Loading**: The system loads all markdown files from the designated directory
2. **Processing**: Documents are split into semantic chunks with configurable size and overlap
3. **Embedding**: Each chunk is converted to vector embeddings and stored in ChromaDB
4. **Query Processing**: When a question is asked, it's converted to an embedding
5. **Retrieval**: Similarity search finds the most relevant document chunks
6. **Generation**: The LLM generates an answer based on the retrieved context
7. **Citation**: All answers include source citations in the format `[filename.md]`

## Project Structure

- [main.py]: Entry point with interactive command-line interface
- [rag_pipeline.py]: Core RAG pipeline orchestration
- [document_processor.py]: Document loading and chunking logic
- [prompt.py]: RAG prompt template
- [config.py]: Configuration settings
- [vector_store.py]: Vector store management (implementation assumed)
- [requirements.txt]: Python package dependencies
- `documents/`: Folder for markdown documentation files

## Troubleshooting

- Ensure your OpenAI API key is correctly set in the `.env` file
- Verify that markdown files are placed in the `documents/` directory
- Check that all required packages are installed in your virtual environment
- If the vector store becomes corrupted, delete the `./vector_store` directory and restart to recreate it
