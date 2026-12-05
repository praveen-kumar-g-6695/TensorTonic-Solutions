import math
import copy

def create_chunk_embeddings(chunks, token_embeddings, attention_masks):
    size = len(chunks)

    output = copy.deepcopy(chunks)
    
    for idx in range(size):
        # This will be having, for the current document/sentenct
        # list of embeddings(of its tokens)
        curr_token_embeddings = token_embeddings[idx]
        atten = attention_masks[idx]

        # Represents the dimenstion of each token vector
        # Produced by the embedding model.
        token_embed_size = len(curr_token_embeddings[0])
        # Represents number of tokens that is there in the
        # current document/sentence.
        curr_tokens = len(curr_token_embeddings)

        embedding = [0 for _ in range(token_embed_size)]

        for dim_idx in range(token_embed_size):
            value = sum([curr_token_embeddings[token_vec_idx][dim_idx] for token_vec_idx in range(curr_tokens) if atten[token_vec_idx]])
            embedding[dim_idx] = value

        l2_norm = math.sqrt(sum([dim**2 for dim in embedding]))
        if l2_norm == 0:
            embedding = [0 for _ in range(token_embed_size)]
        else:
            embedding = [embedding[emb_idx]/l2_norm for emb_idx in range(token_embed_size)]
            
        output[idx]["embedding"] = embedding
        
    return output
