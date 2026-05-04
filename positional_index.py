def build_positional_index(documents_dict):
    positional_index = {}
    
    for doc_id, terms in documents_dict.items():
        for position, term in enumerate(terms):
            if term not in positional_index:
                positional_index[term] = {}
            
            if doc_id not in positional_index[term]:
                positional_index[term][doc_id] = []
            
            positional_index[term][doc_id].append(position)
            
    return positional_index

def phrase_search(index, phrase):
    # phrase is a list of preprocessed terms
    if not phrase:
        return set()
    
    if len(phrase) == 1:
        return set(index.get(phrase[0], {}).keys())
    
    # Start with docs containing the first term
    first_term = phrase[0]
    if first_term not in index:
        return set()
    
    candidate_docs = set(index[first_term].keys())
    
    result_docs = set()
    
    for doc_id in candidate_docs:
        # Get positions of the first term in this doc
        positions = index[first_term][doc_id]
        
        # For each position of the first term, check if subsequent terms follow
        for pos in positions:
            match = True
            for i in range(1, len(phrase)):
                next_term = phrase[i]
                if next_term not in index or doc_id not in index[next_term]:
                    match = False
                    break
                if (pos + i) not in index[next_term][doc_id]:
                    match = False
                    break
            
            if match:
                result_docs.add(doc_id)
                break # Found at least one occurrence in this doc
                
    return result_docs

if __name__ == "__main__":
    # Small test
    test_docs = {
        "doc1": ["artifici", "intellig", "chang", "world"],
        "doc2": ["intellig", "is", "not", "artifici"]
    }
    idx = build_positional_index(test_docs)
    print(f"Phrase 'artifici intellig': {phrase_search(idx, ['artifici', 'intellig'])}")
    print(f"Phrase 'intellig artifici': {phrase_search(idx, ['intellig', 'artifici'])}")
