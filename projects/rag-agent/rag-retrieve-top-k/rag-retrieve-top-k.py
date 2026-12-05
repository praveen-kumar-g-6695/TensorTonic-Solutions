import math
import copy

def retrieve_top_k(query_embedding, chunks, k):
    """
    Returns: ranked copies of the k most similar chunk records with scores
    """
    copy_chunks = copy.deepcopy(chunks)
    size = len(chunks)

    for idx in range(size):
        curr = copy_chunks[idx]["embedding"]
        score = dot_product(curr, query_embedding)
        copy_chunks[idx]["score"] = score

    copy_chunks.sort(key= lambda x: x.get("score"), reverse=True)
    top_k = copy_chunks[:k]
    return top_k
    
def dot_product(vec_a, vec_b):
    vec_a_len = math.sqrt(sum([val**2 for val in vec_a]))
    vec_b_len = math.sqrt(sum([val**2 for val in vec_b]))
    
    vec_a_b = sum([vec_a[idx] * vec_b[idx] for idx in range(len(vec_a))])

    try:
        result = vec_a_b / (vec_a_len * vec_b_len)
    except ZeroDivisionError:
        return 0

    return result
