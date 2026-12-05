import re

ABSTENTION_ANSWER = "I don't know based on the provided context."
CITATION_PATTERN = r"\[([A-Za-z0-9][A-Za-z0-9_-]*)\]"


def validate_citations(answer, retrieved_ids):
    
    if not answer:
        return {"answer":ABSTENTION_ANSWER,"citations":[]}
        
    finds = re.findall(CITATION_PATTERN, answer)
    if not finds:
        return {"answer":ABSTENTION_ANSWER,"citations":[]}
        
    finds_set = set(finds)
    retrieved_ids_set = set(retrieved_ids)

    extras = finds_set - retrieved_ids_set
    if extras:
        return {"answer":ABSTENTION_ANSWER,"citations":[]}
        
    if len(finds) == 1:
        if len(answer) == len(list(finds)[0]):
            return {"answer":ABSTENTION_ANSWER,"citations":[]}

    seen = set()
    citations = []

    for find in finds:
        if find in seen:
            continue

        seen.add(find)
        citations.append(find)
        
    output = {"answer": answer[:].strip(), "citations": citations}

    return output
