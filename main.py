from src.rag_pipeline import RAGPipeline

if __name__ == "__main__":
    rag = RAGPipeline("data/policy.txt")

    while True:
        query = input("/n Ask something (type 'exit' to quit): ")

        if query.lower() == 'exit':
            break
        response = rag.ask(query)
        print(response)
