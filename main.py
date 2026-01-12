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

text = ("My name is Ngo Quang"
"I'm 21 years old. I live in Ha Noi."
"I like eating, sleeping, and coding."
"My email is nhuy30803@gmail.com"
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

#extract age
age_pattern = r'\b\d{1,3}\b'
ages = re.findall(age_pattern, text)    
print("Extracted Ages:\n", ages)
print("." * 60)

#extract email
email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
emails = re.findall(email_pattern, text)
print("Extracted Emails:\n", emails)
print("." * 60)

#extract names (simple heuristic: capitalized words)
name_pattern = r'\b[A-Z][a-z]*\s[A-Z][a-z]*\b'
names = re.findall(name_pattern, text)      
print("Extracted Names:\n", names)
print("." * 60)

#extract liked activities
activity_pattern = r'like\s([a-zA-Z,\s]+)\.'
activities = re.findall(activity_pattern, text)
if activities:
    liked_activities = [activity.strip() for activity in activities[0].split(',')]      
    print("Extracted Liked Activities:\n", liked_activities)
print("." * 60)