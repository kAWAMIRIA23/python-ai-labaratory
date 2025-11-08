# Remove Punctuation
import string

text = "Hello!!!, he said --- and went."
cleaned = "".join(ch for ch in text if ch not in string.punctuation)
print("Text without punctuation:", cleaned)
