import math

def compute_tf(term, document_terms):
    if not document_terms:
        return 0
    return document_terms.count(term)

def compute_idf(term, all_documents_terms):
    n = len(all_documents_terms)
    df = sum(1 for doc in all_documents_terms.values() if term in doc)
    if df == 0:
        return 0
    return math.log10(n / df)

def get_tfidf_vector(document_terms, vocabulary, idf_values):
    vector = []
    for term in vocabulary:
        tf = compute_tf(term, document_terms)
        tfidf = tf * idf_values.get(term, 0)
        vector.append(tfidf)
    return vector

def cosine_similarity(vec1, vec2):
    dot_product = sum(a * b for a, b in zip(vec1, vec2))
    magnitude1 = math.sqrt(sum(a**2 for a in vec1))
    magnitude2 = math.sqrt(sum(b**2 for b in vec2))
    
    if magnitude1 == 0 or magnitude2 == 0:
        return 0.0
    
    return dot_product / (magnitude1 * magnitude2)

def rank_documents(query_terms, documents_dict):
    # 1. Get vocabulary
    vocabulary = set()
    for doc in documents_dict.values():
        vocabulary.update(doc)
    vocabulary = sorted(list(vocabulary))
    
    # 2. Precompute IDF
    idf_values = {term: compute_idf(term, documents_dict) for term in vocabulary}
    
    # 3. Get query vector
    query_vector = get_tfidf_vector(query_terms, vocabulary, idf_values)
    
    # 4. Compute similarity for each doc
    scores = []
    for doc_id, doc_terms in documents_dict.items():
        doc_vector = get_tfidf_vector(doc_terms, vocabulary, idf_values)
        sim = cosine_similarity(query_vector, doc_vector)
        if sim > 0:
            scores.append((doc_id, sim))
            
    # 5. Sort by score
    scores.sort(key=lambda x: x[1], reverse=True)
    return scores
