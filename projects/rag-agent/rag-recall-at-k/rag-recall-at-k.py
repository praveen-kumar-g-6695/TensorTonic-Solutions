def recall_at_k(retrieved_ids: list[str], expected_ids: list[str], k: int) -> float:
    """
    Returns the fraction of unique expected ids found in the first k results.
    """
    top_k = set(retrieved_ids[:k])
    expected_ids_set = set(expected_ids)

    common = top_k & expected_ids_set

    return len(common) / len(expected_ids_set)
