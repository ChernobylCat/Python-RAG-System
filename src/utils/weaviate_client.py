import weaviate
import os
import json

def get_weaviate_client():
    client = weaviate.connect_to_local(
        port=8080,
        grpc_port=50051,
        headers={
            "X-OpenAI-Api-Key": os.getenv("OPENAI_API_KEY", "") # Optional if using local models
        }
    )
    return client

def ensure_schema(client):
    try:
        # Define collections if they don't exist
        # NexusChunk collection
        if not client.collections.exists("NexusChunk"):
             client.collections.create(
                name="NexusChunk",
                vectorizer_config=weaviate.classes.config.Configure.Vectorizer.text2vec_transformers(),
                generative_config=weaviate.classes.config.Configure.Generative.openai(), # Or local
                properties=[
                    weaviate.classes.config.Property(name="content", data_type=weaviate.classes.config.DataType.TEXT),
                    weaviate.classes.config.Property(name="source", data_type=weaviate.classes.config.DataType.TEXT),
                    weaviate.classes.config.Property(name="chunk_index", data_type=weaviate.classes.config.DataType.INT),
                    weaviate.classes.config.Property(name="parent_id", data_type=weaviate.classes.config.DataType.TEXT),
                ]
            )
             print("Created NexusChunk collection")
    except Exception as e:
        print(f"Schema check invalid: {e}")
