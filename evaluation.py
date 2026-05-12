def calculate_metrics(retrieved_docs, relevant_docs):
    retrieved_set = set(retrieved_docs)
    relevant_set = set(relevant_docs)

    true_positives = len(retrieved_set.intersection(relevant_set))

    if len(retrieved_set) > 0:
        precision = true_positives / len(retrieved_set)
    else:
        precision = 0

    if len(relevant_set) > 0:
        recall = true_positives / len(relevant_set)
    else:
        recall = 0

    if (precision + recall) > 0:
        f1 = (2 * precision * recall) / (precision + recall)
    else:
        f1 = 0

    return {
        "precision": precision,
        "recall": recall,
        "f1": f1
    }


def get_demo_ground_truth():
    return {
        "ai": ["doc1.txt", "doc16.txt", "doc17.txt"],
        "space": ["doc2.txt", "doc11.txt"],
        "cooking": ["doc3.txt", "doc15.txt"],
        "football": ["doc4.txt", "doc14.txt"]
    }
