from typing import List, TypedDict
from langchain_core.documents import Document

class AgentState(TypedDict):
    """State for the RAG agent"""
    question: str
    documents: List[Document]
    generation: str