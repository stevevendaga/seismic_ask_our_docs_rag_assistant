from langchain_core.prompts import PromptTemplate

RAG_PROMPT = PromptTemplate(
    input_variables=["context", "question"],
    template="""
You are a technical documentation assistant.

You MUST answer using ONLY the provided context.
If the answer is not in the context, say:
"I cannot find this information in the provided documentation."

Every factual statement MUST include a citation in this format:
[filename.md]

Context:
{context}

Question:
{question}

Answer:
"""
)
