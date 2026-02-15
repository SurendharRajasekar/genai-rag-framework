def generate_answer(context, score):
    if context is None:
        return {
            "answer": None,
            "confidence": 0.2
        }

    return {
        "answer": context,
        "confidence": round(score, 2)
    }
