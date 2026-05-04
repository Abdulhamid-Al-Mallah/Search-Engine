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

st.title("🔍 Mini Search Engine")
st.markdown("Developed for Information Management Systems Homework")

# Cache the document loading and indexing
@st.cache_resource
def initialize_engine():
    raw_docs = utils.load_documents("documents")
    return raw_docs

raw_docs = initialize_engine()
all_doc_ids = list(raw_docs.keys())

# Sidebar settings
st.sidebar.header("Settings")
normalization = st.sidebar.radio("Normalization Method:", ["Stemming", "Lemmatization"])
use_stemming = (normalization == "Stemming")

# Preprocess documents based on selection
processed_docs = {doc_id: preprocessing.preprocess_text(content, use_stemming=use_stemming) 
                  for doc_id, content in raw_docs.items()}

# Build indexes
inv_index = inverted_index.build_inverted_index(processed_docs)
pos_index = positional_index.build_positional_index(processed_docs)

# Search tabs
tab1, tab2, tab3, tab4, tab5 = st.tabs(["Boolean Search", "Phrase Search", "Ranked Retrieval", "Evaluation", "Matrix"])

with tab1:
    st.header("Boolean Search")
    bool_query = st.text_input("Enter Boolean query (e.g., 'ai AND space', 'NOT space')", key="bool")
    
    if bool_query:
        # Spelling Correction
        corrected = spelling.correct_spelling(bool_query.split())
        if corrected:
            st.info(f"Did you mean: **{corrected}**?")
            if st.button("Use correction", key="btn_bool"):
                bool_query = corrected
        
        # Wildcard Check
        if "*" in bool_query:
            results = inverted_index.wildcard_search(inv_index, bool_query)
        else:
            results = inverted_index.boolean_search(inv_index, bool_query, all_doc_ids)
            
        if results:
            st.success(f"Found {len(results)} documents")
            for doc_id in sorted(list(results)):
                with st.expander(doc_id):
                    snippet = utils.get_snippet(raw_docs[doc_id], bool_query.split())
                    st.write(f"**Snippet:** {snippet}")
                    st.text_area("Full Text", raw_docs[doc_id], height=100, key=f"bool_{doc_id}")
        else:
            st.warning("No documents found.")

with tab2:
    st.header("Phrase Search")
    phrase_query = st.text_input("Enter phrase (e.g., 'artificial intelligence')", key="phrase")
    if phrase_query:
        # Spelling Correction
        corrected = spelling.correct_spelling(phrase_query.split())
        if corrected:
            st.info(f"Did you mean: **{corrected}**?")
            if st.button("Use correction", key="btn_phrase"):
                phrase_query = corrected
                
        processed_phrase = preprocessing.preprocess_text(phrase_query, use_stemming=use_stemming)
        results = positional_index.phrase_search(pos_index, processed_phrase)
        if results:
            st.success(f"Found {len(results)} documents")
            for doc_id in sorted(list(results)):
                with st.expander(doc_id):
                    snippet = utils.get_snippet(raw_docs[doc_id], phrase_query.split())
                    st.write(f"**Snippet:** {snippet}")
                    st.text_area("Full Text", raw_docs[doc_id], height=100, key=f"phrase_{doc_id}")
        else:
            st.warning("No documents found.")

with tab3:
    st.header("Ranked Retrieval (TF-IDF)")
    ranked_query = st.text_input("Enter search terms", key="ranked")
    expand = st.checkbox("Enable Query Expansion (Synonyms)")
    
    if ranked_query:
        # Spelling Correction
        corrected = spelling.correct_spelling(ranked_query.split())
        if corrected:
            st.info(f"Did you mean: **{corrected}**?")
            if st.button("Use correction", key="btn_ranked"):
                ranked_query = corrected
        
        processed_query = preprocessing.preprocess_text(ranked_query, use_stemming=use_stemming)
        
        if expand:
            expanded_query = preprocessing.expand_query(processed_query)
            st.caption(f"Expanded query: {', '.join(expanded_query)}")
            processed_query = expanded_query
            
        results = ranking.rank_documents(processed_query, processed_docs)
        if results:
            st.success(f"Found {len(results)} relevant documents")
            for i, (doc_id, score) in enumerate(results):
                with st.expander(f"{i+1}. {doc_id} (Score: {score:.4f})"):
                    snippet = utils.get_snippet(raw_docs[doc_id], ranked_query.split())
                    st.write(f"**Snippet:** {snippet}")
                    st.text_area("Full Text", raw_docs[doc_id], height=100, key=f"ranked_{doc_id}")
        else:
            st.warning("No documents found.")

with tab4:
    st.header("Evaluation Metrics")
    st.write("Calculate Precision, Recall, and F1-Score based on demo ground truth.")
    
    ground_truth = evaluation.get_demo_ground_truth()
    eval_query = st.selectbox("Select a demo query to evaluate:", list(ground_truth.keys()))
    
    if eval_query:
        st.write(f"**Expected relevant documents:** {ground_truth[eval_query]}")
        
        # Perform actual search
        proc_eval = preprocessing.preprocess_text(eval_query, use_stemming=use_stemming)
        actual_results_raw = ranking.rank_documents(proc_eval, processed_docs)
        actual_results = [doc_id for doc_id, score in actual_results_raw]
        
        st.write(f"**Actual retrieved documents:** {actual_results}")
        
        metrics = evaluation.calculate_metrics(actual_results, ground_truth[eval_query])
        
        col1, col2, col3 = st.columns(3)
        col1.metric("Precision", f"{metrics['precision']:.2%}")
        col2.metric("Recall", f"{metrics['recall']:.2%}")
        col3.metric("F1-Score", f"{metrics['f1']:.2%}")

with tab5:
    st.header("Incidence Matrix")
    inc_matrix = incidence_matrix.build_incidence_matrix(processed_docs)
    st.dataframe(inc_matrix)
