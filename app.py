from rag.index_initializer import (
    initialize_pinecone_index
)

from backend.logger import logger

if __name__ == "__main__":

    try:

        logger.info(
            "Initializing Pinecone Index..."
        )

        initialize_pinecone_index()

        logger.info(
            "Pinecone Initialization Completed"
        )

    except Exception as e:

        logger.exception(
            f"Pinecone Initialization Failed: {str(e)}"
        )