import nltk
import re
import string  
# Download required NLTK resources (run once)
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer

#input text
text = "Hello! My name is Nguyễn Hồng Phương Như, I am 20 years old. I am a motivated learner who enjoys English, creativity, and challenges. I believe in growth, balance & effort! Contact me via email: nhutina4112005@gmail.com #Hello @Future!"

print("Original Text:")
print(text) 

#tokenization
tokens = word_tokenize(text)
print("\nTokens:")
print(tokens)

#lowercasing
lowercased_tokens = [token.lower() for token in tokens]
print("\nLowercased Tokens:")
print(lowercased_tokens)

#stopword removal
stop_words = set(stopwords.words('english'))
filtered_tokens = [token for token in lowercased_tokens if token not in stop_words]
print("\nFiltered Tokens (Stopwords Removed):")
print(filtered_tokens)

#punctuation removal
punctuation_removed_tokens = [token for token in filtered_tokens if token not in string.punctuation]
print("\nPunctuation Removed Tokens:")
print(punctuation_removed_tokens)

#stemming
stemmer = PorterStemmer()
stemmed_tokens = [stemmer.stem(token) for token in punctuation_removed_tokens]
print("\nStemmed Tokens:") 
print(stemmed_tokens)

#lemmatization
lemmatizer = WordNetLemmatizer()
lemmatized_tokens = [lemmatizer.lemmatize(token) for token in punctuation_removed_tokens]
print("\nLemmatized Tokens:")
print(lemmatized_tokens)

#text normalization function
def normalize_text(input_text):
    tokens = word_tokenize(input_text)
    lowercased_tokens = [token.lower() for token in tokens]
    stop_words = set(stopwords.words('english'))
    filtered_tokens = [token for token in lowercased_tokens if token not in stop_words]
    punctuation_removed_tokens = [token for token in filtered_tokens if token not in string.punctuation]
    lemmatizer = WordNetLemmatizer()
    lemmatized_tokens = [lemmatizer.lemmatize(token) for token in punctuation_removed_tokens]
    return lemmatized_tokens

#regex-based extraction
def extract_emails(input_text):
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    emails = re.findall(email_pattern, input_text)
    return emails
def extract_name(input_text):
    name_pattern = r"My name is ([A-Za-z\s]+)"
    names = re.findall(name_pattern, input_text)
    return names
def extract_age(input_text):
    age_pattern = r"I am (\d+) years old"
    ages = re.findall(age_pattern, input_text)
    return ages
emails = extract_emails(text)
names = extract_name(text)
ages = extract_age(text)
print("\nExtracted Emails:")
print(emails)
print("\nExtracted Names:")
print(names)
print("\nExtracted Ages:")
print(ages)
normalized_tokens = normalize_text(text)
print("\nNormalized Tokens from Function:")
print(normalized_tokens)
