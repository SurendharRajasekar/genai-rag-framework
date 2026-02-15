from src.data_loader import load_text
from src.chunker import chunk_text
from src.retriever import Retriever
from src.generator import generate_answer


class RAGPipeline:
    def __init__(self, file_path):
        text = load_text(file_path)
        chunks = chunk_text(text)
        self.retriever = Retriever(chunks)

    def ask(self, query):
        context, score = self.retriever.retrieve(query)
        return generate_answer(context, score)
