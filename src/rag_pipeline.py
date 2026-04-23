def load_knowledge():
    with open("data/knowledge.md", "r") as f:
        return f.read()
    
from src.llm import generate
from src.rag_pipeline import load_knowledge

def retrieve_answer(query: str) -> str:
    knowledge = load_knowledge()

    prompt = f"""
    Answer the user question using ONLY the knowledge below.

    Knowledge:
    {knowledge}

    Question: {query}
    """
    return generate(prompt)