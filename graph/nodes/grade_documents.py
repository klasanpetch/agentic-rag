from graph.chains.retrieval_grader import retrieval_grader_chain
from graph.state import AgentState

def grade_documents(state: AgentState) -> AgentState:
    filter_docs = []
    question = state['question']
    docs = state['documents']
    
    for doc in docs:
        if retrieval_grader_chain.invoke({'document':doc, 'question':question}).score == 'yes':
            filter_docs.append(doc)
    return {'documents': filter_docs}
    