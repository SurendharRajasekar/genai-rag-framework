from src.rag_pipeline import RAGPipeline


def test_known_query():
    rag = RAGPipeline("data/policy.txt")
    result = rag.ask("is bumper damage covered?")
    assert "bumper" in result["answer"].lower()
    assert result["confidence"] > 0.5


def test_unkown_query():
    rag = RAGPipeline("data/policy.txt")
    result = rag.ask("does policy cover boat travel?")
    assert result["answer"] is None
