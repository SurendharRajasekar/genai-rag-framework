from sentence_transformers import SentenceTransformer
from src.config import EMBEDDING_MODEL

model = SentenceTransformer(EMBEDDING_MODEL)


def embed_texts(texts):
    return model.encode(texts).astype("float32")


def embed_query(query):
    return model.encode([query]).astype("float32")
