# read pdf
from langchain_community.document_loaders import PyPDFLoader
# chunk
from langchain_text_splitters import RecursiveCharacterTextSplitter
# embedding
from langchain_huggingface import HuggingFaceEmbeddings
# vector store
from langchain_pinecone import PineconeVectorStore
from dotenv import load_dotenv
import os
from typing import List
from langchain_core.documents import Document
load_dotenv()

# print(os.listdir("docs"))
# vectorstore = PineconeVectorStore(
#     index_name=os.environ["PINECONE_INDEX_NAME"], embedding=embeddings
# )

def load_document(docs_path: str) -> List[Document]:
    all_documents=[]
    for doc in os.listdir(docs_path):
        if doc.endswith(".pdf"):
            # print(f"Loading {doc}")
            loader = PyPDFLoader(os.path.join(docs_path, doc))
            documents = loader.load()
            all_documents.extend(documents)
    return all_documents

# print(load_document("docs"))

def split_document(documents: List[Document]) -> List[Document]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
    )
    return splitter.split_documents(documents)

# print(split_document(load_document("docs")))


def get_embeddings() -> HuggingFaceEmbeddings:
    return HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

def main():
    documents = load_document("docs")
    chunks = split_document(documents)
    embeddings = get_embeddings()
    print("Embedding model loaded")
    PineconeVectorStore.from_documents(
        documents=chunks, 
        embedding=embeddings, 
        index_name=os.environ["PINECONE_INDEX_NAME"]
    )
    print("Documents loaded into Pinecone")

if __name__ == "__main__":
    main()