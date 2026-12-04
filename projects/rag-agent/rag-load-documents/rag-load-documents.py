def chunk_document(text, chunk_size, overlap):
    """
    Returns: normalized overlapping text chunks
    """
    print(text)
    if text=="":
        return []
        
    stride = chunk_size - overlap

    text = text.split()
    if not text:
        return []
    chunks = []

    chunk_id = 0

    words = len(text)

    while True:
        st_id = chunk_id * stride
        end_id = st_id + chunk_size

        if end_id >= words:
            group = text[st_id:]
            chunks.append(group)
            break
        
        group = text[st_id:end_id]
        chunks.append(group)
        chunk_id += 1

    result = [" ".join(word_group) for word_group in chunks]

    return result
