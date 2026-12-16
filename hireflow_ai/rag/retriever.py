
from pinecone import EmbedQuery

from hireflow_ai.rag.pinecone_store import get_index

NAMESPACE = "hr-policies"


def retrieve_policy(question: str, top_k: int = 5):

    index = get_index()

    results = index.documents.search(
        namespace=NAMESPACE,
        top_k=top_k,
        score_by=[
            EmbedQuery(
                field="text",
                query=question
            )
        ],
        include_fields=[
            "text",
            "source",
            "page",
            "category"
        ]
    )

    retrieved_chunks = []

    for match in results.matches:

        retrieved_chunks.append({
            "text": match.get("text", ""),
            "source": match.get("source", "Unknown"),
            "page": match.get("page"),
            "category": match.get("category", "general"),
            "score": match.score
        })

    return retrieved_chunks
