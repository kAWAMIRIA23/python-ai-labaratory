#(a)Write a python program to remove stop words for a given passage from a text file using
#NLTK?

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

nltk.download('punkt_tag')
nltk.download('stopwords')

# Read passage from a text file
with open(r"C:\Users\KMM\Desktop\New folder\21.txt", "r") as file:
    text = file.read()

# Tokenize and remove stopwords
stop_words = set(stopwords.words('english'))
words = word_tokenize(text) 
filtered_words = [w for w in words if w.lower() not in stop_words and w.isalpha()]

print("Original Text:") 
print(text)
print("\nText after removing stopwords:")
print(" ".join(filtered_words))