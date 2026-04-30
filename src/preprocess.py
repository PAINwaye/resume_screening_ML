import re

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r'\W+', ' ', text)
    return text