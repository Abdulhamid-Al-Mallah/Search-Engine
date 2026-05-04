import os
import preprocessing
import incidence_matrix
import inverted_index
import positional_index
import ranking
import utils

def main():
    print("Welcome to the Mini Search Engine!")
    
    # 1. Load Documents
    raw_docs = utils.load_documents("documents")
    if not raw_docs:
        print("No documents found. Please add .txt files to 'documents' folder.")
        return
    
    # 2. Preprocess Documents
    processed_docs = {}
    for doc_id, content in raw_docs.items():
        processed_docs[doc_id] = preprocessing.preprocess_text(content)
    
    all_doc_ids = list(processed_docs.keys())
    
    # 3. Build Indexes
    print("Building indexes...")
    inc_matrix = incidence_matrix.build_incidence_matrix(processed_docs)
    inv_index = inverted_index.build_inverted_index(processed_docs)
    pos_index = positional_index.build_positional_index(processed_docs)
    print("Indexes built successfully.\n")
    
    while True:
        print("\nMain Menu:")
        print("1. Show Preprocessing Demo")
        print("2. Show Incidence Matrix (partial)")
        print("3. Boolean Search (e.g., 'ai AND space', 'NOT space')")
        print("4. Phrase Search (e.g., 'artificial intelligence')")
        print("5. Ranked Retrieval (TF-IDF + Cosine Similarity)")
        print("6. Compare Stemming vs Lemmatization")
        print("7. Exit")
        
        choice = input("\nEnter your choice (1-7): ").strip()
        
        if choice == '1':
            doc_id = all_doc_ids[0]
            print(f"\nDocument: {doc_id}")
            print(f"Original Text: {raw_docs[doc_id]}")
            print(f"Processed Terms: {processed_docs[doc_id]}")
            
        elif choice == '2':
            print("\nIncidence Matrix (first 10 terms):")
            print(inc_matrix.head(10))
            
        elif choice == '3':
            query = input("Enter Boolean query (use AND, OR, NOT): ")
            results = inverted_index.boolean_search(inv_index, query, all_doc_ids)
            utils.display_results(results, "Boolean Search", query.split(), raw_docs)
            
        elif choice == '4':
            phrase = input("Enter phrase: ")
            processed_phrase = preprocessing.preprocess_text(phrase)
            results = positional_index.phrase_search(pos_index, processed_phrase)
            utils.display_results(results, "Phrase Search", phrase.split(), raw_docs)
            
        elif choice == '5':
            query = input("Enter search terms: ")
            processed_query = preprocessing.preprocess_text(query)
            results = ranking.rank_documents(processed_query, processed_docs)
            utils.display_results(results, "Ranked Retrieval", query.split(), raw_docs)
            
        elif choice == '6':
            print("\nPerformance Comparison (Stemming vs Lemmatization):")
            sample_text = "The quick brown foxes were jumping over the lazy dogs."
            print(f"Original: {sample_text}")
            print(f"Stemmed:    {preprocessing.preprocess_text(sample_text, use_stemming=True)}")
            print(f"Lemmatized: {preprocessing.preprocess_text(sample_text, use_stemming=False)}")
            
        elif choice == '7':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
