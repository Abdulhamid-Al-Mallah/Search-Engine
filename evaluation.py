def calculate_metrics(retrieved_docs, relevant_docs):
    retrieved_set = set(retrieved_docs)
    relevant_set = set(relevant_docs)
    
    true_positives = len(retrieved_set.intersection(relevant_set))
    
    precision = true_positives / len(retrieved_set) if len(retrieved_set) > 0 else 0
    recall = true_positives / len(relevant_set) if len(relevant_set) > 0 else 0
    
    f1 = (2 * precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
    
    return {
        "precision": precision,
        "recall": recall,
        "f1": f1
    }

def get_demo_ground_truth():
    # Simulated ground truth for demo
    # We add/remove some docs to show that the metrics actually calculate something
    return {
        "ai": ["doc1.txt", "doc16.txt", "doc17.txt"], # Engine might miss doc17
        "space": ["doc2.txt", "doc11.txt"], # doc11 is about climate but mentions solar (space-related)
        "cooking": ["doc3.txt", "doc15.txt"], # doc15 is coffee, related to cooking?
        "football": ["doc4.txt", "doc14.txt"] # doc14 is exercise
    }
