
import nltk
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk.corpus import wordnet
from nltk import pos_tag

# Download required NLTK resources
nltk.download("punkt_tab", quiet=True)
nltk.download("wordnet", quiet=True)
nltk.download("omw-1.4", quiet=True)
nltk.download("averaged_perceptron_tagger_eng", quiet=True)


stemmer = PorterStemmer()
lemmatizer = WordNetLemmatizer()


def tokenize_text(text):
    """Split text into individual tokens."""
    return word_tokenize(text)


def stem_tokens(tokens):
    """Convert words into their stem forms."""
    return [
        stemmer.stem(token) if token.isalpha() else token
        for token in tokens
    ]


def get_wordnet_pos(tag):
    """Convert NLTK POS tags into WordNet POS tags."""

    if tag.startswith("J"):
        return wordnet.ADJ
    elif tag.startswith("V"):
        return wordnet.VERB
    elif tag.startswith("N"):
        return wordnet.NOUN
    elif tag.startswith("R"):
        return wordnet.ADV

    return wordnet.NOUN


def lemmatize_tokens(tokens):
    """Convert words into dictionary forms using POS tagging."""

    tagged_tokens = pos_tag(tokens)

    lemmatized_tokens = []

    for token, tag in tagged_tokens:
        if token.isalpha():
            pos = get_wordnet_pos(tag)
            lemma = lemmatizer.lemmatize(token, pos=pos)
            lemmatized_tokens.append(lemma)
        else:
            lemmatized_tokens.append(token)

    return lemmatized_tokens
