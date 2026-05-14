import os
from dotenv import load_dotenv

load_dotenv()

from graph.graph import app

def main():
    result = app.invoke({'question':'What is RAG?'})

    print(result["generation"])


if __name__ == "__main__":
    main()
