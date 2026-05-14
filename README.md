# Agentic RAG — AI Engineer Q&A Chatbot

An agentic RAG system that answers questions about how to become a better AI Engineer. It intelligently routes each question to either a vector database or the web, then generates a grounded response.

## Architecture

![Graph](assets/graph.png)

**Flow:**
1. User asks a question
2. **Router** decides: is this in the knowledge base, or does it need a web search?
3. If **RAG path** → retrieve from Pinecone → grade documents → generate (or fall back to web search if no relevant docs found)
4. If **Web search path** → search with Tavily → generate

## Tech Stack

| Layer | Tool |
|---|---|
| LLM | Anthropic Claude (Haiku and Sonnet in this project) |
| Agent framework | LangGraph |
| Vector database | Pinecone |
| Embeddings | HuggingFace `all-MiniLM-L6-v2` (local) |
| Web search | Tavily |
| UI | Streamlit |
| Observability | LangSmith |
| Package manager | uv |

## Setup

**1. Clone the repo**
```bash
git clone https://github.com/klasanpetch/agentic-rag.git
cd agentic-rag
```

**2. Install dependencies**
```bash
uv sync
```

**3. Configure environment variables**

Create a `.env` file in the root:
```
ANTHROPIC_API_KEY=
PINECONE_API_KEY=
PINECONE_INDEX_NAME=
TAVILY_API_KEY=
LANGSMITH_TRACING=
LANGSMITH_ENDPOINT=
LANGSMITH_API_KEY=
LANGSMITH_PROJECT=
```

**4. Add documents and run ingestion**

Place PDF files in the `docs/` folder, then:
```bash
uv run python ingestion.py
```

**5. Run the app**
```bash
uv run streamlit run app.py
```

## Project Structure

```
agentic-rag/
├── graph/
│   ├── nodes/          # retrieve, grade, web_search, generate
│   ├── chains/         # router, retrieval_grader
│   ├── state.py        # AgentState definition
│   └── graph.py        # LangGraph workflow
├── docs/               # PDF files for ingestion
├── ingestion.py        # PDF → chunks → embeddings → Pinecone
├── app.py              # Streamlit UI
└── main.py             # CLI test script
```

## How It Works

The agent uses **structured output** (Pydantic) throughout — no string parsing, no brittle comparisons.

- **Router chain** returns `Literal["retrieve_documents", "web_search"]`
- **Retrieval grader** returns `Literal["yes", "no"]` per document
- If at least one retrieved document is graded relevant → generate directly
- If no relevant documents found → fall back to web search → generate

## Demo

### Out-of-scope question → Web Search path

Question: *"How do I cook pizza?"* — not in the knowledge base, routed directly to web search.

![Cook pizza response](assets/cook_pizza.png)

LangSmith trace showing the web search path:

![Trace: cook pizza](assets/trace_cook_pizza.png)

---

### In-scope question → RAG path

Question: *"Which courses do you recommend for an AI engineer? Give me 3 advanced courses."*

![AI Engineer question response](assets/ai_engineer_question.png)

LangSmith trace showing the RAG path:

![Trace: AI engineer question](assets/trace_ai_engineer_question.png)

Structured output from the retrieval grader — Pydantic enforces `yes`/`no` only, no ambiguous text:

![Structured LLM output](assets/structure_llm_ai_question.png)
