from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import Literal

class Grade(BaseModel):
    score: Literal["yes", "no"]


llm = ChatAnthropic(model="claude-haiku-4-5-20251001")
structured_llm_grade = llm.with_structured_output(Grade)

system_prompt = """You are a grader assessing relevance of a retrieved document to a user question.
If the document contains keywords related to the question, grade it as relevant.
Give a binary score 'yes' or 'no'."""

prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("human", "Retrieved document: {document}\nQuestion: {question}")
])

retrieval_grader_chain = prompt | structured_llm_grade
