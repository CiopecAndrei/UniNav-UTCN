import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

stop_words = set(stopwords.words('english')) 
stemmer = PorterStemmer() 

def preprocess_text(text):
    tokens = nltk.word_tokenize(text.lower())
    
    processed_tokens = []
    for word in tokens:
        if not word.isalnum():
            continue
            
        if word in stop_words:
            continue
            
        processed_tokens.append(stemmer.stem(word))
        
    return processed_tokens