from langchain.tools import tool
from rag.document_loader import upsert_documents
from rag.rag_service import retrieve_documents
from sql.queries import get_order_status


@tool
def rag_search_tool(user_query: str):
    """Search healthcare manuals and SOP documents"""

    try:
        context = retrieve_documents(user_query)
        return context

    except Exception as e:
        return f"RAG Retrieval Failed: {str(e)}"


@tool
def document_upsert_tool(pdf_path: str):
    """Upsert healthcare PDF documents into Pinecone"""

    try:
        return upsert_documents(pdf_path)

    except Exception as e:
        return f"Upsert Failed: {str(e)}"


@tool
def order_status_tool(order_id: str):
    """Get customer order delivery status"""

    try:
        result = get_order_status(order_id)

        if result:
            return (
                f"Order ID: {result[0]}\n"
                f"Delivery Status: {result[1]}\n"
                f"Delivery Date: {result[2]}"
            )

        return "Order not found"

    except Exception as e:
        return f"SQL Query Failed: {str(e)}"