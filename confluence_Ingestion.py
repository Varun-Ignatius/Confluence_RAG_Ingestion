import os
from dotenv import load_dotenv
from langchain_community.document_loaders import ConfluenceLoader

load_dotenv()

confluence_url = os.getenv("CONFLUENCE_URL")
confluence_username = os.getenv("CONFLUENCE_USERNAME")
confluence_api_token = os.getenv("CONFLUENCE_API_TOKEN")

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


if __name__ == "__main__":
    space_key = "FH"
    pages = get_confluence_pages(space_key)
    print(f"Found {len(pages)} pages:\n")
    for i, page in enumerate(pages, 1):
        title = page.metadata.get("title", "Untitled")
        print(f"{i}. {title}")

