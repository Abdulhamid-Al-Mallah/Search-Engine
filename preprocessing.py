import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk.stem.snowball import SnowballStemmer
from nltk.corpus import wordnet


def preprocess_text(text, use_stemming=True, language='english'):
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    tokens = text.split()
    
    try:
        stop_words = set(stopwords.words(language))
        tokens = [t for t in tokens if t not in stop_words]
    except OSError:
        pass

    if use_stemming:
        if language in SnowballStemmer.languages:
            stemmer = SnowballStemmer(language)
            result = [stemmer.stem(t) for t in tokens]
        else:
            stemmer = PorterStemmer()
            result = [stemmer.stem(t) for t in tokens]
    else:
        if language == 'english':
            lemmatizer = WordNetLemmatizer()
            result = [lemmatizer.lemmatize(t) for t in tokens]
        else:
            result = tokens

    return result


def expand_query(query_terms):
    expanded = set(query_terms)
    for term in query_terms:
        for syn in wordnet.synsets(term):
            for lemma in syn.lemmas():
                synonym = lemma.name().lower().replace('_', ' ')
                if ' ' not in synonym:
                    expanded.add(synonym)
    return list(expanded)


if __name__ == "__main__":
    sample = "The students are studying and eating apples."
    print("Original:", sample)
    print("Stemmed:", preprocess_text(sample, use_stemming=True))
    print("Lemmatized:", preprocess_text(sample, use_stemming=False))
