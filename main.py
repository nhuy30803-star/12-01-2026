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

text = ("My name is Ngo Quang Huy."
"I'm 21 years old. I live in Ha Noi."
"I like eating, sleeping, and coding."
)

print("Original Text:\n", text) 
print("." * 60)

# Tokenization
tokens = word_tokenize(text)
print("Tokens:\n", tokens)
print("." * 60)

#lowercasing
lower_tokens = [token.lower() for token in tokens]
print("Lowercase Tokens:\n", lower_tokens)
print("." * 60)