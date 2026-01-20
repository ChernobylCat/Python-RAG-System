from typing import List
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
import uuid

def chunk_documents(documents: List[Document], chunk_size=500, chunk_overlap=50) -> List[Document]:
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len,
        is_separator_regex=False,
    )
    
    chunks = text_splitter.split_documents(documents)
    
    # Enrich chunks with metadata
    for i, chunk in enumerate(chunks):
        chunk.metadata["chunk_id"] = str(uuid.uuid4())
        chunk.metadata["chunk_index"] = i
        # Ensure source is present
        if "source" not in chunk.metadata:
            chunk.metadata["source"] = "unknown"
            
    print(f"Split {len(documents)} docs into {len(chunks)} chunks.")
    return chunks
