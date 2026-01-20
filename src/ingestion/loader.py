import os
from typing import List
from langchain_community.document_loaders import PyPDFLoader, UnstructuredMarkdownLoader
from langchain_core.documents import Document

def load_documents(source_dir: str) -> List[Document]:
    documents = []
    if not os.path.exists(source_dir):
        os.makedirs(source_dir)
        print(f"Created {source_dir}, please put documents there.")
        return []

    for filename in os.listdir(source_dir):
        file_path = os.path.join(source_dir, filename)
        if filename.endswith(".pdf"):
            loader = PyPDFLoader(file_path)
            documents.extend(loader.load())
        elif filename.endswith(".md"):
            loader = UnstructuredMarkdownLoader(file_path)
            documents.extend(loader.load())
    
    print(f"Loaded {len(documents)} document pages.")
    return documents
