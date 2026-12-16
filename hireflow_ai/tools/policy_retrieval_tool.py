
from hireflow_ai.rag.retriever import retrieve_policy


def search_hr_policies(question: str) -> dict:
    """
    Search official HR policy documents using Pinecone.

    Args:
        question: Employee's HR policy question.

    Returns:
        Relevant HR policy passages and their source documents.
    """

    try:

        results = retrieve_policy(question, top_k=5)

        if not results:
            return {
                "status": "not_found",
                "message": (
                    "No relevant HR policy information "
                    "was found. HR confirmation is required."
                ),
                "sources": []
            }

        passages = []

        for item in results:

            if not item["text"].strip():
                continue

            passages.append({
                "content": item["text"],
                "source": item["source"],
                "page": item["page"],
                "relevance_score": item["score"]
            })

        if not passages:
            return {
                "status": "not_found",
                "message": "No usable policy passages found.",
                "sources": []
            }

        return {
            "status": "success",
            "message": "Relevant HR policies retrieved.",
            "results": passages
        }

    except Exception as error:

        return {
            "status": "error",
            "message": f"Policy retrieval failed: {str(error)}"
        }
