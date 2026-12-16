
import os

from dotenv import load_dotenv
from pinecone import Pinecone, SchemaBuilder

load_dotenv(".env")

api_key = os.getenv("PINECONE_API_KEY")
index_name = os.getenv("PINECONE_INDEX", "hireflow-hr-policies")

if not api_key:
    raise ValueError("PINECONE_API_KEY is missing")

pc = Pinecone(api_key=api_key)


def create_index():
    existing_indexes = pc.indexes.list()
    index_names = [item.name for item in existing_indexes]

    if index_name in index_names:
        print(f"Index already exists: {index_name}")
        return

    schema = (
        SchemaBuilder()
        .add_string_field(
            "text",
            embed={
                "model": "llama-text-embed-v2",
                "dimension": 1024
            }
        )
        .build()
    )

    pc.indexes.create(
        name=index_name,
        schema=schema
    )

    print(f"Created Pinecone index: {index_name}")


def get_index():
    return pc.Index(index_name)
