from rag_pipeline import RAPipeline
from rich.console import Console

console = Console()

def main():
    
    console.print("[bold green]Ask Our Docs - RAG Assistant[/bold green]")
    # Initialize the RAG bot
    bot = RAPipeline()
    
    # Check if vector store exists, if not, create it
    try:
        bot.vector_store_manager.load_vector_store()
        print("Loaded existing vector store.")
    except FileNotFoundError:
        print("No existing vector store found. Creating new one...")
        bot.setup_rag_system()
    
    print("\nSeismic Documentation Q&A Bot Ready!")
    print("Type 'quit' or 'exit' to stop.\n")
    
    while True:
        # Get user question
        question = console.input("\n[bold blue]Enter your question (or 'exit'): [/bold blue]").strip()
        
        if question.lower() in ['quit', 'exit']:
            print("Thank you for using the Seismic Documentation Q&A Bot!")
            break
        
        if not question:
            continue
        
        # Get and display the answer
        print("\nThinking...\n")
        answer = bot.process_query(question)

        console.print("\n[bold yellow]Answer:[/bold yellow]")
        print(f"Answer: {answer}\n")


if __name__ == "__main__":
    main()