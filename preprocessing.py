"""Text normalization shared by the training notebook and API."""
import re


def clean_text(text: str) -> str:
    text = re.sub(r"<.*?>", " ", text)
    return re.sub(r"[^a-zA-Z\s]", "", text).lower().strip()
