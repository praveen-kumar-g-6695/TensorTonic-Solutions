def precision_recall_at_k(recommended: list, relevant: list, k: int) -> list[float]:
    """
    Returns [precision, recall] as a list of two floats.
    """
    top_k = set(recommended[:k])
    relevant_set = set(relevant)
    recall = len(top_k&relevant_set) / len(relevant)

    precision_k = len(top_k&relevant_set) / k

    return [precision_k, recall]
    