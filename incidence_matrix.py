import pandas as pd

def build_incidence_matrix(documents_dict):
    # Get all unique terms (vocabulary)
    vocabulary = set()
    for doc_id in documents_dict:
        vocabulary.update(documents_dict[doc_id])
    
    vocabulary = sorted(list(vocabulary))
    doc_ids = sorted(list(documents_dict.keys()))
    
    # Initialize the matrix with zeros
    matrix = []
    
    for term in vocabulary:
        row = []
        for doc_id in doc_ids:
            if term in documents_dict[doc_id]:
                row.append(1)
            else:
                row.append(0)
        matrix.append(row)
    
    # Create a DataFrame for easy viewing
    df = pd.DataFrame(matrix, index=vocabulary, columns=doc_ids)
    return df

if __name__ == "__main__":
    # Small test
    test_docs = {
        "doc1": ["ai", "chang", "world"],
        "doc2": ["space", "explor", "import"]
    }
    print("Incidence Matrix:")
    print(build_incidence_matrix(test_docs))
