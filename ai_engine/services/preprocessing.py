import re

def clean_complaint(text):
    text = text.strip()
    text = re.sub(r'\s+', ' ', text)
    return text