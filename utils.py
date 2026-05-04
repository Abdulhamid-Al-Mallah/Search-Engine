import os

def load_documents(directory):
    documents = {}
    if not os.path.exists(directory):
        print(f"Error: Directory {directory} not found.")
        return documents
        
    for filename in os.listdir(directory):
        if filename.endswith(".txt"):
            path = os.path.join(directory, filename)
            with open(path, 'r', encoding='utf-8') as f:
                documents[filename] = f.read()
    return documents

def get_snippet(text, query_terms, length=100):
    # Find the first occurrence of any query term
    text_lower = text.lower()
    first_pos = -1
    for term in query_terms:
        pos = text_lower.find(term.lower())
        if pos != -1 and (first_pos == -1 or pos < first_pos):
            first_pos = pos
    
    if first_pos == -1:
        return text[:length] + "..."
    
    start = max(0, first_pos - length // 2)
    end = min(len(text), start + length)
    snippet = text[start:end]
    
    if start > 0:
        snippet = "..." + snippet
    if end < len(text):
        snippet = snippet + "..."
        
    return snippet

def display_results(results, method_name, query_terms=None, raw_docs=None):
    print(f"\n--- Results for {method_name} ---")
    if not results:
        print("No documents found.")
    else:
        # Check for ranked results (list of tuples)
        if isinstance(results, list) and len(results) > 0 and isinstance(results[0], tuple):
            for i, (doc_id, score) in enumerate(results):
                print(f"{i+1}. {doc_id} (Score: {score:.4f})")
                if raw_docs and doc_id in raw_docs and query_terms:
                    snippet = get_snippet(raw_docs[doc_id], query_terms)
                    print(f"   Snippet: {snippet}")
        # Check for Boolean or Phrase results (set or list of IDs)
        elif isinstance(results, (set, list)):
            for doc_id in sorted(list(results)):
                print(f"Document ID: {doc_id}")
                if raw_docs and doc_id in raw_docs and query_terms:
                    snippet = get_snippet(raw_docs[doc_id], query_terms)
                    print(f"   Snippet: {snippet}")
    print("-" * 30)
