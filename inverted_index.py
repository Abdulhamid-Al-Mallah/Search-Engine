import re

def build_inverted_index(documents_dict):
    inverted_index = {}
    
    for doc_id, terms in documents_dict.items():
        # Remove duplicates for inverted index posting list
        unique_terms = set(terms)
        for term in unique_terms:
            if term not in inverted_index:
                inverted_index[term] = set()
            inverted_index[term].add(doc_id)
            
    return inverted_index

def wildcard_search(index, pattern):
    # Support for simple * wildcard
    regex_pattern = "^" + pattern.replace("*", ".*") + "$"
    matched_docs = set()
    for term in index.keys():
        if re.match(regex_pattern, term):
            matched_docs.update(index[term])
    return matched_docs

def boolean_search(index, query, all_doc_ids):
    # Simple Boolean parser for 'term1 AND term2', 'term1 OR term2', 'NOT term1'
    # Keeping it simple for junior style
    
    query = query.lower().strip()
    
    # Case 1: term1 AND term2
    if ' and ' in query:
        parts = query.split(' and ')
        term1, term2 = parts[0].strip(), parts[1].strip()
        set1 = index.get(term1, set())
        set2 = index.get(term2, set())
        return set1.intersection(set2)
    
    # Case 2: term1 OR term2
    elif ' or ' in query:
        parts = query.split(' or ')
        term1, term2 = parts[0].strip(), parts[1].strip()
        set1 = index.get(term1, set())
        set2 = index.get(term2, set())
        return set1.union(set2)
    
    # Case 3: NOT term1
    elif query.startswith('not '):
        term = query.replace('not ', '').strip()
        term_docs = index.get(term, set())
        return set(all_doc_ids) - term_docs
    
    # Case 4: Single term
    else:
        return index.get(query, set())

if __name__ == "__main__":
    # Small test
    test_docs = {
        "doc1": ["ai", "chang", "world"],
        "doc2": ["space", "explor", "ai"]
    }
    idx = build_inverted_index(test_docs)
    all_ids = list(test_docs.keys())
    print(f"Index: {idx}")
    print(f"Search 'ai AND space': {boolean_search(idx, 'ai AND space', all_ids)}")
    print(f"Search 'ai OR space': {boolean_search(idx, 'ai OR space', all_ids)}")
    print(f"Search 'NOT space': {boolean_search(idx, 'NOT space', all_ids)}")
