from rag.document_loader import (
    upsert_documents
)

from backend.logger import logger


def run_upsert():

    documents = [

        "documents/manuals/mri_machine_manual.pdf",

        "documents/compliance/fda_compliance_guidelines.pdf",

        "documents/SOPs/installation_sop.pdf"
    ]

    for doc in documents:

        try:

            logger.info(
                f"Upserting Document: {doc}"
            )

            result = upsert_documents(doc)

            logger.info(result)

        except Exception as e:

            logger.exception(
                f"Upsert Failed For {doc}: {str(e)}"
            )


if __name__ == "__main__":

    run_upsert()