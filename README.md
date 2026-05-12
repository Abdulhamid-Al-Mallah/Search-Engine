# Mini Search Engine

A search engine project in Python for Information Management Systems homework.

## Features
- Document Preprocessing (case folding, tokenization, stop-word removal, stemming/lemmatization)
- Incidence Matrix
- Inverted Index with Boolean queries (AND, OR, NOT)
- Positional Index with phrase search
- Ranked Retrieval using TF-IDF and Cosine Similarity
- Wildcard Search
- Spelling Correction
- Query Expansion (synonyms)
- Evaluation Metrics (Precision, Recall, F1-Score)
- Web Interface (Streamlit)
- Document Snippets in results
- Stemming vs Lemmatization comparison

## Requirements
- Python 3.x
- pandas, nltk, streamlit, pyspellchecker

Install dependencies:
```
pip install pandas nltk streamlit pyspellchecker
```

## How to Run

### Web Interface
```
python -m streamlit run app.py --server.headless true
```

### Command Line
```
python main.py
```

## Project Structure
- `documents/` - 20 text documents
- `app.py` - Streamlit web app
- `main.py` - CLI menu
- `preprocessing.py` - text normalization
- `incidence_matrix.py` - term-document matrix
- `inverted_index.py` - inverted index and boolean/wildcard search
- `positional_index.py` - positional index and phrase search
- `ranking.py` - TF-IDF and cosine similarity
- `spelling.py` - spelling correction
- `evaluation.py` - precision, recall, f1
- `utils.py` - loading documents and snippets
