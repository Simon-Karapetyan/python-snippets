"""
sentence_tokenizer.py

Splits text into sentences using nltk's sentence tokenizer.
"""

import nltk
from nltk.tokenize import sent_tokenize

# Download tokenizer models (only once)
nltk.download("punkt", quiet=True)

def tokenize_sentences(text: str) -> list[str]:
    """
    Tokenizes text into sentences.

    Args:
        text (str): Input text.

    Returns:
        list[str]: List of sentences.
    """
    return sent_tokenize(text)


if __name__ == "__main__":
    sample_text = "Hello there! How are you doing today? I hope everything's fine. Let's code."
    sentences = tokenize_sentences(sample_text)
    for i, sentence in enumerate(sentences, 1):
        print(f"{i}: {sentence}")
