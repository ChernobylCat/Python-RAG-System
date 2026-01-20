import os
import sys
from dotenv import load_dotenv

# Add project root to path
sys.path.append(os.getcwd())

from src.ingestion.loader import load_documents
from src.ingestion.chunking import chunk_documents
from src.utils.weaviate_client import get_weaviate_client, ensure_schema

def ingest_data():
    load_dotenv()
    
    # 1. Load Docs
    docs_dir = os.path.join(os.getcwd(), "documents")
    documents = load_documents(docs_dir)
    if not documents:
        print("No documents found to ingest.")
        return

    # 2. Chunk Docs
    chunks = chunk_documents(documents)

    # 3. Connect to Weaviate
    client = get_weaviate_client()
    ensure_schema(client)
    
    collection = client.collections.get("NexusChunk")

    # 4. Batch Insert
    print(f"Inserting {len(chunks)} chunks into Weaviate...")
    
    with collection.batch.dynamic() as batch:
        for chunk in chunks:
            batch.add_object(
                properties={
                    "content": chunk.page_content,
                    "source": chunk.metadata.get("source", "unknown"),
                    "chunk_index": chunk.metadata.get("chunk_index", 0),
                    # "parent_id": ... (Optional: if we implement ParentDocumentRetriever later)
                },
                # Weaviate will auto-vectorize using the configured module (text2vec-transformers)
            )
            
    print("Ingestion complete!")
    client.close()

if __name__ == "__main__":
    ingest_data()
