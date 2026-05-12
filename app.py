import streamlit as st
import preprocessing
import incidence_matrix
import inverted_index
import positional_index
import ranking
import utils
import os
import spelling
import evaluation

st.set_page_config(page_title="Mini Search Engine", layout="wide")

st.title("Mini Search Engine")
st.markdown("Developed for Information Management Systems Homework")


@st.cache_resource
def initialize_engine():
    raw_docs = utils.load_documents("documents")
    return raw_docs


raw_docs = initialize_engine()
all_doc_ids = utils.sort_documents(raw_docs.keys())

st.sidebar.header("Settings")
normalization = st.sidebar.radio("Normalization Method:", ["Stemming", "Lemmatization"])
use_stemming = (normalization == "Stemming")

language_choice = st.sidebar.selectbox("Language:", ["English", "Turkish", "Arabic"])
language = language_choice.lower()

processed_docs = {}
for doc_id, content in raw_docs.items():
    processed_docs[doc_id] = preprocessing.preprocess_text(content, use_stemming=use_stemming, language=language)

inv_index = inverted_index.build_inverted_index(processed_docs)
pos_index = positional_index.build_positional_index(processed_docs)

tab_pre, tab_matrix, tab_inverted, tab_positional, tab_ranked, tab_eval = st.tabs([
    "Preprocessing",
    "Incidence Matrix", 
    "Inverted Index (Boolean & Wildcard)", 
    "Positional Index (Phrase)", 
    "Ranked Retrieval", 
    "Evaluation"
])

with tab_pre:
    st.header("Preprocessing & Normalization")
    st.write("Compare Stemming vs Lemmatization on a sample text.")
    sample_text = st.text_area("Sample Text", "The quick brown foxes were jumping over the lazy dogs.")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Stemming")
        st.write(preprocessing.preprocess_text(sample_text, use_stemming=True, language=language))
    with col2:
        st.subheader("Lemmatization")
        st.write(preprocessing.preprocess_text(sample_text, use_stemming=False, language=language))
        
    st.subheader("Document Preprocessing Demo")
    doc_id_demo = st.selectbox("Select Document", all_doc_ids)
    if doc_id_demo:
        st.write("**Original Text:**")
        st.write(raw_docs[doc_id_demo])
        mode_str = "Stemming"
        if not use_stemming:
            mode_str = "Lemmatization"
        st.write("**Processed Terms (" + mode_str + "):**")
        st.write(processed_docs[doc_id_demo])

with tab_matrix:
    st.header("Incidence Matrix")
    inc_matrix = incidence_matrix.build_incidence_matrix(processed_docs)
    st.dataframe(inc_matrix)

with tab_inverted:
    st.header("Inverted Index (Boolean & Wildcard Search)")
    st.caption("Tip: Use AND, OR, NOT for boolean logic. Use * for wildcard queries (e.g., comput*).")
    bool_query = st.text_input("Enter query", key="bool")

    if bool_query:
        corrected = spelling.correct_spelling(bool_query.split())
        if corrected:
            st.info("Did you mean: **" + corrected + "**?")
            if st.button("Use correction", key="btn_bool"):
                bool_query = corrected

        if "*" in bool_query:
            results = inverted_index.wildcard_search(inv_index, bool_query)
            st.write("Executed **Wildcard Search**")
        else:
            results = inverted_index.boolean_search(inv_index, bool_query, all_doc_ids)
            st.write("Executed **Boolean Search**")

        if results:
            st.success("Found " + str(len(results)) + " documents")
            for doc_id in utils.sort_documents(results):
                with st.expander(doc_id):
                    snippet = utils.get_snippet(raw_docs[doc_id], bool_query.replace("*", "").split())
                    st.write("**Snippet:** " + snippet)
                    st.text_area("Full Text", raw_docs[doc_id], height=100, key="bool_" + doc_id)
        else:
            st.warning("No documents found.")

with tab_positional:
    st.header("Positional Index (Phrase Search)")
    phrase_query = st.text_input("Enter phrase (e.g., 'artificial intelligence')", key="phrase")
    if phrase_query:
        corrected = spelling.correct_spelling(phrase_query.split())
        if corrected:
            st.info("Did you mean: **" + corrected + "**?")
            if st.button("Use correction", key="btn_phrase"):
                phrase_query = corrected

        processed_phrase = preprocessing.preprocess_text(phrase_query, use_stemming=use_stemming, language=language)
        results = positional_index.phrase_search(pos_index, processed_phrase)
        if results:
            st.success("Found " + str(len(results)) + " documents")
            for doc_id in utils.sort_documents(results):
                with st.expander(doc_id):
                    snippet = utils.get_snippet(raw_docs[doc_id], phrase_query.split())
                    st.write("**Snippet:** " + snippet)
                    st.text_area("Full Text", raw_docs[doc_id], height=100, key="phrase_" + doc_id)
        else:
            st.warning("No documents found.")

with tab_ranked:
    st.header("Ranked Retrieval (TF-IDF)")
    ranked_query = st.text_input("Enter search terms", key="ranked")
    expand = st.checkbox("Enable Query Expansion (Synonyms)")

    if ranked_query:
        corrected = spelling.correct_spelling(ranked_query.split())
        if corrected:
            st.info("Did you mean: **" + corrected + "**?")
            if st.button("Use correction", key="btn_ranked"):
                ranked_query = corrected

        processed_query = preprocessing.preprocess_text(ranked_query, use_stemming=use_stemming, language=language)

        if expand:
            expanded_query = preprocessing.expand_query(processed_query)
            st.caption("Expanded query: " + ", ".join(expanded_query))
            processed_query = expanded_query

        results = ranking.rank_documents(processed_query, processed_docs)
        if results:
            st.success("Found " + str(len(results)) + " relevant documents")
            for i in range(len(results)):
                doc_id = results[i][0]
                score = results[i][1]
                label = str(i + 1) + ". " + doc_id + " (Score: " + str(round(score, 4)) + ")"
                with st.expander(label):
                    snippet = utils.get_snippet(raw_docs[doc_id], ranked_query.split())
                    st.write("**Snippet:** " + snippet)
                    st.text_area("Full Text", raw_docs[doc_id], height=100, key="ranked_" + doc_id)
        else:
            st.warning("No documents found.")

with tab_eval:
    st.header("Evaluation Metrics")
    st.write("Calculate Precision, Recall, and F1-Score based on demo ground truth.")

    ground_truth = evaluation.get_demo_ground_truth()
    eval_query = st.selectbox("Select a demo query to evaluate:", list(ground_truth.keys()))

    if eval_query:
        st.write("**Expected relevant documents:** " + str(ground_truth[eval_query]))

        proc_eval = preprocessing.preprocess_text(eval_query, use_stemming=use_stemming, language=language)
        actual_results_raw = ranking.rank_documents(proc_eval, processed_docs)
        actual_results = []
        for doc_id, score in actual_results_raw:
            actual_results.append(doc_id)

        st.write("**Actual retrieved documents:** " + str(actual_results))

        metrics = evaluation.calculate_metrics(actual_results, ground_truth[eval_query])

        col1, col2, col3 = st.columns(3)
        col1.metric("Precision", str(round(metrics['precision'] * 100, 2)) + "%")
        col2.metric("Recall", str(round(metrics['recall'] * 100, 2)) + "%")
        col3.metric("F1-Score", str(round(metrics['f1'] * 100, 2)) + "%")
