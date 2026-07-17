from rag.embedding_service import embeddings
from rag.pinecone_client import index


def retrieve_documents(user_query, top_k=3):

    query_embedding = embeddings.embed_query(user_query)

    response = index.query(
        vector=query_embedding,
        top_k=top_k,
        include_metadata=True
    )

    contexts = []

    for match in response["matches"]:
        contexts.append(match["metadata"]["text"])

    return "\n".join(contexts)