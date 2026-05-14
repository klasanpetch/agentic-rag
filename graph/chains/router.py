from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import Literal

class Router(BaseModel):
    destination: Literal["retrieve_documents", "web_search"]

llm = ChatAnthropic(model="claude-haiku-4-5-20251001")
structured_llm_router = llm.with_structured_output(Router)

system_prompt = """You are an expert at routing a user question to either a retrieve_documents or web search.

The retrieve_documents contains documents about how to become a better AI Engineer, 
including topics like RAG, LangChain, LangGraph, embeddings, vector databases, 
and AI engineering best practices.

Use retrieve_documents for questions related to these topics.
Use web_search for questions about current events or topics not covered above.

Return ONLY 'retrieve_documents' or 'web_search' — no explanation."""

prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("human", "Question: {question}")
])

router_chain = prompt | structured_llm_router
