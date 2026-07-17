from pinecone import Pinecone, ServerlessSpec
from backend.config import (
    PINECONE_API_KEY,
    PINECONE_INDEX,
    PINECONE_CLOUD,
    PINECONE_REGION
)

pc = Pinecone(api_key=PINECONE_API_KEY)


def initialize_pinecone_index():

    existing_indexes = [i["name"] for i in pc.list_indexes()]

    if PINECONE_INDEX not in existing_indexes:

        pc.create_index(
            name=PINECONE_INDEX,
            dimension=1536,
            metric="cosine",
            spec=ServerlessSpec(
                cloud=PINECONE_CLOUD,
                region=PINECONE_REGION
            )
        )

        print(f"Index created: {PINECONE_INDEX}")

    else:
        print("Index already exists")