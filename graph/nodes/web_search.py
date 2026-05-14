from dotenv import load_dotenv
load_dotenv()
from langchain_tavily import TavilySearch
from graph.state import AgentState
from langchain_core.documents import Document

web_search_tool = TavilySearch(max_results=3)

def web_search(state: AgentState) -> AgentState:
    question = state['question']
    result = web_search_tool.invoke(question)
    docs = [Document(page_content=r["content"]) for r in result["results"]]
    return {'documents' : docs}

