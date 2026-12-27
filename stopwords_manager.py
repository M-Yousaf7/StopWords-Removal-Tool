
import nltk
from nltk.corpus import stopwords

# Download the English stopwords dataset if it is not available.
nltk.download("stopwords", quiet=True)


# Words that should be preserved because they can affect sentence meaning.
PROTECTED_WORDS = {
    "not",
    "no",
    "nor",
    "never",
    "cannot",
    "but",
    "too",
    "very",
    "will",
    "don't",
    "doesn't",
    "didn't"
}


def get_stopwords():
    """Return English stopwords excluding protected words."""

    english_stopwords = set(stopwords.words("english"))

    # Preserve important words.
    english_stopwords = english_stopwords - PROTECTED_WORDS

    return english_stopwords


def remove_stopwords(tokens, custom_stopwords=None):
    """Remove standard and user-defined stopwords from tokens."""

    stopword_set = get_stopwords()

    # Add custom stopwords if provided.
    if custom_stopwords:
        custom_words = {
            word.lower() for word in custom_stopwords
        }
        stopword_set.update(custom_words)

    cleaned_tokens = []
    removed_words = []

    for token in tokens:
        if token.lower() in stopword_set:
            removed_words.append(token)
        else:
            cleaned_tokens.append(token)

    return cleaned_tokens, removed_words
