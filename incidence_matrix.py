import pandas as pd


def build_incidence_matrix(documents_dict):
    vocabulary = set()
    for doc_id in documents_dict:
        vocabulary.update(documents_dict[doc_id])

    vocabulary = sorted(list(vocabulary))
    
    def get_num(d):
        n = ""
        for c in d:
            if c.isdigit():
                n += c
        if n == "":
            return 0
        return int(n)
        
    doc_ids = sorted(list(documents_dict.keys()), key=get_num)

    matrix = []
    for term in vocabulary:
        row = []
        for doc_id in doc_ids:
            if term in documents_dict[doc_id]:
                row.append(1)
            else:
                row.append(0)
        matrix.append(row)

    df = pd.DataFrame(matrix, index=vocabulary, columns=doc_ids)
    return df


if __name__ == "__main__":
    test_docs = {
        "doc1": ["ai", "chang", "world"],
        "doc2": ["space", "explor", "import"]
    }
    print("Incidence Matrix:")
    print(build_incidence_matrix(test_docs))
