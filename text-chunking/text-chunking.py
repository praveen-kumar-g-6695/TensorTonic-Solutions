def text_chunking(tokens: list, chunk_size: int, overlap: int) -> list:
    """
    Returns fixed-size token chunks with the requested overlap.
    """
    step = chunk_size - overlap

    st_idx = 0
    chunk_idx = 0
    chunks = []

    tokens_size = len(tokens)
    while st_idx < tokens_size:
        end_idx = st_idx + chunk_size
        chunk = tokens[st_idx:end_idx]
        chunks.append(chunk)

        if end_idx >= tokens_size:
            break

        # Increment all
        chunk_idx += 1
        st_idx = chunk_idx * step

    return chunks
        