import os
from dotenv import load_dotenv
from langchain_community.document_loaders import ConfluenceLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
import chromadb
from langchain_chroma import Chroma

load_dotenv()

confluence_url = os.getenv("CONFLUENCE_URL")
confluence_username = os.getenv("CONFLUENCE_USERNAME")
confluence_api_token = os.getenv("CONFLUENCE_API_TOKEN")
chroma_api_key = os.getenv("chroma_api_key")
chroma_tenant = os.getenv("chroma_tenant")
chroma_database = os.getenv("chroma_database")
chroma_Client = chromadb.CloudClient(
  api_key=chroma_api_key,
  tenant=chroma_tenant,
  database=chroma_database
)
    

def get_confluence_pages(space_key):
    print(f"Connecting to confluence at {confluence_url}")

    loader = ConfluenceLoader(
        url=confluence_url,
        username=confluence_username,
        api_key=confluence_api_token
    )
    print("Fetching pages from space: ", space_key)
    pages = loader.load(space_key=space_key)
    return pages

def split_documents(documents):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    return text_splitter.split_documents(documents)
    


def store_embeddings_in_chroma(chunks):
    embeddings = OllamaEmbeddings(model="nomic-embed-text")
    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        client=chroma_Client,
        collection_name="confluence_docs"
    )
    print(f"Stored embeddings for {len(chunks)} chunks")
    return vector_store
    

if __name__ == "__main__":
    space_key = "FH"
    pages = get_confluence_pages(space_key)
    print(f"Found {len(pages)} pages:\n")
    for i, page in enumerate(pages, 1):
        title = page.metadata.get("title", "Untitled")
        print(f"{i}. {title}")
    chunks = split_documents(pages)
    print(f"Split {len(pages)} pages into {len(chunks)} chunks")
    vectors = store_embeddings_in_chroma(chunks)
    print("Embeddings stored successfully")
        

