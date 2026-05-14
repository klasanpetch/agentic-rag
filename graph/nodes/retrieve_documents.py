import os
from graph.state import AgentState
from langchain_pinecone import PineconeVectorStore
from ingestion import get_embeddings
from dotenv import load_dotenv

load_dotenv()

vectorstore = PineconeVectorStore(
    index_name=os.environ["PINECONE_INDEX_NAME"], embedding=get_embeddings()
)

def retrieve_documents(state: AgentState) -> AgentState:
    question = state["question"]
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
    docs = retriever.invoke(question)
    return {"documents": docs}

