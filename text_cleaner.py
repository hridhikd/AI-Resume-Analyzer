
import re

def clean_text(text):

    # Convert text to lowercase
    text = text.lower()

    # Remove unnecessary special characters
    # Preserve important symbols in technical skills
    text = re.sub(r"[^\w\s+#./-]", " ", text)

    # Remove extra spaces and newlines
    text = re.sub(r"\s+", " ", text)

    return text.strip()
