import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer

# Download necessary NLTK data (already done)
# try:
#     nltk.data.find('corpora/stopwords')
#     nltk.data.find('corpora/wordnet')
# except LookupError:
#     nltk.download('stopwords')
#     nltk.download('wordnet')
#     nltk.download('omw-1.4')

def preprocess_text(text, use_stemming=True):
    # 1. Case Folding
    text = text.lower()
    
    # 2. Punctuation Removal
    text = re.sub(r'[^\w\s]', '', text)
    
    # 3. Tokenization
    tokens = text.split()
    
    # 4. Stop-word Removal
    stop_words = set(stopwords.words('english'))
    tokens = [t for t in tokens if t not in stop_words]
    
    # 5. Stemming or Lemmatization
    if use_stemming:
        stemmer = PorterStemmer()
        result = [stemmer.stem(t) for t in tokens]
    else:
        lemmatizer = WordNetLemmatizer()
        result = [lemmatizer.lemmatize(t) for t in tokens]
    
    return result
    
from nltk.corpus import wordnet

def expand_query(query_terms):
    expanded = set(query_terms)
    for term in query_terms:
        for syn in wordnet.synsets(term):
            for lemma in syn.lemmas():
                # Add only simple single-word synonyms
                synonym = lemma.name().lower().replace('_', ' ')
                if ' ' not in synonym:
                    expanded.add(synonym)
    return list(expanded)

if __name__ == "__main__":
    # Small test
    sample = "The students are studying and eating apples."
    print(f"Original: {sample}")
    print(f"Stemmed: {preprocess_text(sample, use_stemming=True)}")
    print(f"Lemmatized: {preprocess_text(sample, use_stemming=False)}")
