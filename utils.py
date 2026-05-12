import os


def get_doc_number(doc_name):
    num_str = ""
    for char in doc_name:
        if char.isdigit():
            num_str += char
    if num_str == "":
        return 0
    return int(num_str)


def sort_documents(doc_list):
    return sorted(list(doc_list), key=get_doc_number)


def load_documents(directory):
    documents = {}
    if not os.path.exists(directory):
        print("Error: Directory " + directory + " not found.")
        return documents

    for filename in os.listdir(directory):
        if filename.endswith(".txt"):
            path = os.path.join(directory, filename)
            with open(path, 'r', encoding='utf-8') as f:
                documents[filename] = f.read()
    return documents


def get_snippet(text, query_terms, length=100):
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
    print("\n--- Results for " + method_name + " ---")
    if not results:
        print("No documents found.")
    else:
        if isinstance(results, list) and len(results) > 0 and isinstance(results[0], tuple):
            for i, (doc_id, score) in enumerate(results):
                print(str(i + 1) + ". " + doc_id + " (Score: " + str(round(score, 4)) + ")")
                if raw_docs and doc_id in raw_docs and query_terms:
                    snippet = get_snippet(raw_docs[doc_id], query_terms)
                    print("   Snippet: " + snippet)
        elif isinstance(results, (set, list)):
            for doc_id in sort_documents(results):
                print("Document ID: " + doc_id)
                if raw_docs and doc_id in raw_docs and query_terms:
                    snippet = get_snippet(raw_docs[doc_id], query_terms)
                    print("   Snippet: " + snippet)
    print("-" * 30)
