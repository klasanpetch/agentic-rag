from langchain_anthropic import ChatAnthropic
from graph.state import AgentState

llm = ChatAnthropic(model="claude-sonnet-4-6")

def generate_response(state: AgentState) -> AgentState:
    question = state["question"]
    documents = state["documents"]
    context = "\n\n".join([doc.page_content for doc in documents])
    response = llm.invoke(f"""
    Answer the question based on the context below.
    Context: {context}
    Question: {question}
    """)
    return {"generation": response.content}