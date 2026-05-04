# Mini Search Engine

A simple and powerful search engine project implemented in Python for an Information Management Systems homework.

## Features
### Core Features
- **Document Preprocessing**: Case folding, punctuation removal, tokenization, stop-word removal, and stemming/lemmatization.
- **Incidence Matrix**: Binary representation of terms across documents.
- **Inverted Index**: Posting lists supporting Boolean queries (AND, OR, NOT).
- **Positional Index**: Supporting exact phrase queries.
- **Ranked Retrieval**: TF-IDF weighting and Cosine Similarity for ranking documents.

### Bonus Features (Extra Credit)
- **Document Snippets**: View search results with relevant text context.
- **Stemming vs Lemmatization**: Performance and results comparison between different normalization methods.
- **Wildcard Search**: Support for wildcard queries (e.g., `comput*`).
- **Spelling Correction**: Intelligent "Did you mean?" suggestions for misspelled queries.
- **Query Expansion**: Automatic synonym detection using WordNet.
- **Evaluation Metrics**: Built-in calculation for Precision, Recall, and F1-Score.
- **Web Interface**: A modern graphical user interface built with Streamlit.

## Requirements
- Python 3.x
- Libraries: `pandas`, `nltk`, `streamlit`, `pyspellchecker`

Install all dependencies:
```bash
pip install pandas nltk streamlit pyspellchecker
```

## How to Run
### 1. Web Interface (Recommended)
Run the professional web dashboard:
```bash
python -m streamlit run app.py --server.headless true
```

### 2. Command Line Interface (CLI)
Run the simple console menu:
```bash
python main.py
```

## Project Structure
- `documents/`: The text document collection (20 samples included).
- `app.py`: Main Streamlit web application.
- `main.py`: Main CLI menu application.
- `preprocessing.py`: Handles text normalization (Stemming/Lemmatization).
- `incidence_matrix.py`: Logic for the term-document matrix.
- `inverted_index.py`: Logic for the inverted index and Boolean/Wildcard search.
- `positional_index.py`: Logic for the positional index and phrase search.
- `ranking.py`: TF-IDF and Cosine Similarity calculations.
- `spelling.py`: Spelling correction logic.
- `evaluation.py`: Precision, Recall, and F1-Score logic.
- `utils.py`: Helper functions for snippets and loading files.
