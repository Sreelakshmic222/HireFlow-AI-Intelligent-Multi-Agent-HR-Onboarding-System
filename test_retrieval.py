from hireflow_ai.rag.retriever import retrieve_policy

question = "What are the standard working hours?"

try:
    results = retrieve_policy(question, top_k=5)

    print("\nRetrieved results:")

    for result in results:
        print("\nSource:", result.get("source"))
        print("Page:", result.get("page"))
        print("Score:", result.get("score"))
        print("Content:", result.get("text"))

except Exception as e:
    print("Retrieval failed:", repr(e))
