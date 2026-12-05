def build_context(retrieved_chunks, max_words):
    """
    Returns: labeled context containing the longest ranked prefix that fits
    """
    words = 0

    acc_idx = 0
    size_chunks = len(retrieved_chunks)
    
    while acc_idx < size_chunks:
        curr = retrieved_chunks[acc_idx]
        curr_words = len(curr["text"].split())
        if words + curr_words <= max_words:
            words += curr_words
            acc_idx += 1
        else:
            break
    context = ""
    for idx in range(acc_idx):
        curr = retrieved_chunks[idx]
        context += f"[{curr['id']}]\n{curr['text']}\n\n"
    if context:
        context = context[:-2]

    return context