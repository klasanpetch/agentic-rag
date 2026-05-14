from langgraph.graph import StateGraph, END
from graph.state import AgentState
from graph.nodes.retrieve_documents import retrieve_documents
from graph.nodes.generate_response import generate_response
from graph.nodes.web_search import web_search
from graph.nodes.grade_documents import grade_documents
from graph.chains.router import router_chain

def route_question(state: AgentState) -> str:
    return router_chain.invoke({"question": state["question"]}).destination

def decide_after_grade(state:AgentState)->str:
    if len(state['documents'])>0:
        return "generate_response"
    else:
        return "web_search"

def build_graph():
    workflow = StateGraph(AgentState)


    workflow.add_node('retrieve_documents',retrieve_documents)
    workflow.add_node('web_search',web_search)
    workflow.add_node('grade_documents',grade_documents)
    workflow.add_node('generate_response',generate_response)

    workflow.set_conditional_entry_point(route_question,
    {
        "retrieve_documents":"retrieve_documents",
        "web_search":"web_search"
    })
    
    workflow.add_edge("retrieve_documents", "grade_documents")
    workflow.add_edge("web_search", "generate_response")
    workflow.add_conditional_edges("grade_documents",decide_after_grade,
    {
        "generate_response":"generate_response",
        "web_search":"web_search"
    })
    workflow.add_edge("generate_response", END)

    app = workflow.compile()

    app.get_graph().draw_mermaid_png(output_file_path="graph.png")
    return app

app=build_graph()

