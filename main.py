import os
import preprocessing
import incidence_matrix
import inverted_index
import positional_index
import ranking
import utils
import spelling
import evaluation


def main():
    print("Welcome to the Mini Search Engine!")

    raw_docs = utils.load_documents("documents")
    if not raw_docs:
        print("No documents found. Please add .txt files to 'documents' folder.")
        return

    print("\nSelect Normalization Method:")
    print("1. Stemming")
    print("2. Lemmatization")
    norm_choice = input("Enter choice (1-2) [default 1]: ").strip()
    
    if norm_choice == '2':
        use_stemming = False
    else:
        use_stemming = True

    print("\nSelect Language:")
    print("1. English")
    print("2. Turkish")
    print("3. Arabic")
    lang_choice = input("Enter choice (1-3) [default 1]: ").strip()
    
    if lang_choice == '2':
        language = 'turkish'
    elif lang_choice == '3':
        language = 'arabic'
    else:
        language = 'english'

    print("\nProcessing documents...")

    processed_docs = {}
    for doc_id, content in raw_docs.items():
        processed_docs[doc_id] = preprocessing.preprocess_text(content, use_stemming=use_stemming, language=language)

    all_doc_ids = utils.sort_documents(processed_docs.keys())

    print("Building indexes...")
    inc_matrix = incidence_matrix.build_incidence_matrix(processed_docs)
    inv_index = inverted_index.build_inverted_index(processed_docs)
    pos_index = positional_index.build_positional_index(processed_docs)
    print("Indexes built successfully.\n")

    while True:
        print("\nMain Menu:")
        print("1. Show Preprocessing Demo")
        print("2. Show Incidence Matrix (partial)")
        print("3. Boolean & Wildcard Search (e.g., 'ai AND space', 'comput*')")
        print("4. Phrase Search (e.g., 'artificial intelligence')")
        print("5. Ranked Retrieval (TF-IDF + Cosine Similarity)")
        print("6. Evaluation Metrics (Precision, Recall, F1)")
        print("7. Compare Stemming vs Lemmatization")
        print("8. Run All Tasks Demo (Presentation Mode)")
        print("9. Exit")

        choice = input("\nEnter your choice (1-9): ").strip()

        if choice == '1':
            doc_id = all_doc_ids[0]
            print("\nDocument: " + doc_id)
            print("Original Text: " + raw_docs[doc_id])
            print("Processed Terms: " + str(processed_docs[doc_id]))

        elif choice == '2':
            print("\nIncidence Matrix (first 10 terms):")
            print(inc_matrix.head(10))

        elif choice == '3':
            query = input("Enter Boolean/Wildcard query (use AND, OR, NOT, or *): ")
            corrected = spelling.correct_spelling(query.split())
            if corrected:
                ans = input("Did you mean '" + corrected + "'? (y/n): ")
                if ans.lower() == 'y':
                    query = corrected

            if "*" in query:
                results = inverted_index.wildcard_search(inv_index, query)
                utils.display_results(results, "Wildcard Search", [query.replace("*", "")], raw_docs)
            else:
                results = inverted_index.boolean_search(inv_index, query, all_doc_ids)
                utils.display_results(results, "Boolean Search", query.split(), raw_docs)

        elif choice == '4':
            phrase = input("Enter phrase: ")
            corrected = spelling.correct_spelling(phrase.split())
            if corrected:
                ans = input("Did you mean '" + corrected + "'? (y/n): ")
                if ans.lower() == 'y':
                    phrase = corrected

            processed_phrase = preprocessing.preprocess_text(phrase, use_stemming=use_stemming, language=language)
            results = positional_index.phrase_search(pos_index, processed_phrase)
            utils.display_results(results, "Phrase Search", phrase.split(), raw_docs)

        elif choice == '5':
            query = input("Enter search terms: ")
            corrected = spelling.correct_spelling(query.split())
            if corrected:
                ans = input("Did you mean '" + corrected + "'? (y/n): ")
                if ans.lower() == 'y':
                    query = corrected
            
            processed_query = preprocessing.preprocess_text(query, use_stemming=use_stemming, language=language)
            
            expand = input("Enable Query Expansion (Synonyms)? (y/n): ")
            if expand.lower() == 'y':
                expanded_query = preprocessing.expand_query(processed_query)
                print("Expanded Query: " + str(expanded_query))
                processed_query = expanded_query

            results = ranking.rank_documents(processed_query, processed_docs)
            utils.display_results(results, "Ranked Retrieval", query.split(), raw_docs)

        elif choice == '6':
            print("\nEvaluation Metrics (Ground Truth Validation):")
            ground_truth = evaluation.get_demo_ground_truth()
            for eval_query, expected in ground_truth.items():
                print("\nQuery: '" + eval_query + "'")
                proc_eval = preprocessing.preprocess_text(eval_query, use_stemming=use_stemming, language=language)
                results_raw = ranking.rank_documents(proc_eval, processed_docs)
                actual_results = []
                for doc_id, score in results_raw:
                    actual_results.append(doc_id)
                metrics = evaluation.calculate_metrics(actual_results, expected)
                print("Precision: " + str(round(metrics['precision'] * 100, 2)) + "%")
                print("Recall: " + str(round(metrics['recall'] * 100, 2)) + "%")
                print("F1-Score: " + str(round(metrics['f1'] * 100, 2)) + "%")

        elif choice == '7':
            print("\nPerformance Comparison (Stemming vs Lemmatization):")
            sample_text = "The quick brown foxes were jumping over the lazy dogs."
            print("Original: " + sample_text)
            print("Stemmed:    " + str(preprocessing.preprocess_text(sample_text, use_stemming=True, language=language)))
            print("Lemmatized: " + str(preprocessing.preprocess_text(sample_text, use_stemming=False, language=language)))

        elif choice == '8':
            print("\n=== PRESENTATION MODE: RUNNING ALL TASKS ===")
            print("\n--- TASK 1 & 2: Data Preparation & Preprocessing ---")
            print("Loaded " + str(len(raw_docs)) + " documents.")
            doc_id = all_doc_ids[0]
            print("Example (" + doc_id + ") Original: " + raw_docs[doc_id][:50] + "...")
            print("Example (" + doc_id + ") Processed: " + str(processed_docs[doc_id][:5]) + "...")

            print("\n--- TASK 3: Incidence Matrix ---")
            print(inc_matrix.head(3))

            print("\n--- TASK 4: Inverted Index (Boolean Search) ---")
            demo_bool = "world"
            print("Query: '" + demo_bool + "'")
            res_bool = inverted_index.boolean_search(inv_index, demo_bool, all_doc_ids)
            print("Results: " + str(utils.sort_documents(res_bool)))

            print("\n--- BONUS FEATURE 1: Wildcard Search ---")
            demo_wild = "art*"
            print("Query: '" + demo_wild + "'")
            res_wild = inverted_index.wildcard_search(inv_index, demo_wild)
            print("Results: " + str(utils.sort_documents(res_wild)))

            print("\n--- BONUS FEATURE 2: Spelling Correction ---")
            demo_spell = "artifisial intelligense"
            print("Original Misspelled Query: '" + demo_spell + "'")
            if spelling.correct_spelling(demo_spell.split()):
                print("Corrected by SpellChecker: '" + spelling.correct_spelling(demo_spell.split()) + "'")
            else:
                print("No correction needed.")

            print("\n--- TASK 5: Positional Index (Phrase Search) ---")
            demo_phrase = "space exploration"
            print("Query: '" + demo_phrase + "'")
            res_phrase = positional_index.phrase_search(pos_index, preprocessing.preprocess_text(demo_phrase, use_stemming=use_stemming, language=language))
            print("Results: " + str(utils.sort_documents(res_phrase)))

            print("\n--- TASK 6: Ranked Retrieval (TF-IDF + Cosine) ---")
            demo_rank = "important space"
            print("Query: '" + demo_rank + "'")
            res_rank = ranking.rank_documents(preprocessing.preprocess_text(demo_rank, use_stemming=use_stemming, language=language), processed_docs)
            if res_rank:
                for i in range(min(3, len(res_rank))):
                    print(str(i+1) + ". " + res_rank[i][0] + " (Score: " + str(round(res_rank[i][1], 4)) + ")")
            else:
                print("No results.")
                
            print("\n--- BONUS FEATURE 3: Query Expansion (Synonyms) ---")
            demo_syn = "car"
            print("Original Query: '" + demo_syn + "'")
            expanded = preprocessing.expand_query([demo_syn])
            print("Expanded Query using WordNet: " + str(expanded))
            
            print("\n--- BONUS FEATURE 4: Evaluation Metrics ---")
            demo_eval = "space"
            print("Evaluating Query: '" + demo_eval + "'")
            expected_docs = evaluation.get_demo_ground_truth()[demo_eval]
            eval_res = ranking.rank_documents(preprocessing.preprocess_text(demo_eval, use_stemming=use_stemming, language=language), processed_docs)
            actual_eval_res = []
            for doc_id, score in eval_res:
                actual_eval_res.append(doc_id)
            metrics = evaluation.calculate_metrics(actual_eval_res, expected_docs)
            print("F1-Score achieved: " + str(round(metrics['f1'] * 100, 2)) + "%")

            print("\n=== END OF PRESENTATION DEMO ===")

        elif choice == '9':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
