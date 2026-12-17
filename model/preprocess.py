import re

# Same cleaning steps used in the notebook
def clean_text(text):
    text = text.lower()                               # lowercase
    text = re.sub(r"(http|www)\S+", " url ", text)    # replace links
    text = re.sub(r"[^a-z]", " ", text)               # keep letters only
    text = re.sub(r"\s+", " ", text).strip()          # remove extra spaces
    return text
