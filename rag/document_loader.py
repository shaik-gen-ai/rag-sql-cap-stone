from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from rag.embedding_service import embeddings
from rag.pinecone_client import index
import uuid


def upsert_documents(pdf_path):

    loader = PyPDFLoader(pdf_path)
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = splitter.split_documents(docs)

    vectors = []

    for chunk in chunks:
        embedding = embeddings.embed_query(chunk.page_content)
        
        vectors.append(
            {
                "id": str(uuid.uuid4()),
                "values": embedding,
                "metadata": {
                    "text": chunk.page_content
                }
            }
        )
    
    index.upsert(vectors=vectors)
    
    return f"Successfully upserted {len(vectors)} chunks"