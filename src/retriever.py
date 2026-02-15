from src.embedder import embed_texts, embed_query
from src.vector_store import build_faiss_index, search
from src.config import TOP_K, SIMILARITY_THRESHOLD


class Retriever:
    def __init__(self, chunks):
        self.chunks = chunks
        embeddings = embed_texts(chunks)
        self.index = build_faiss_index(embeddings)

    def retrieve(self, query):
        query_embedding = embed_query(query)
        distances, indices = search(self.index, query_embedding, TOP_K)

        score = float(distances[0][0])
        idx = int(indices[0][0])

        if score < SIMILARITY_THRESHOLD:
            return None, score

        return self.chunks[idx], score
