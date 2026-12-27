
from preprocessing import (
    tokenize_text,
    stem_tokens,
    lemmatize_tokens
)

from stopwords_manager import remove_stopwords


# Sample input text
text = "The students are studying NLP and they are not wasting their time."


# 1. Tokenization
tokens = tokenize_text(text)

# 2. Stopword Removal
cleaned_tokens, removed_words = remove_stopwords(tokens)

# 3. Stemming
stemmed_tokens = stem_tokens(cleaned_tokens)

# 4. Lemmatization
lemmatized_tokens = lemmatize_tokens(cleaned_tokens)


# Display results
print("\n========== NLP PROJECT TEST ==========")

print("\nOriginal Text:")
print(text)

print("\nTokens:")
print(tokens)

print("\nRemoved Stopwords:")
print(removed_words)

print("\nCleaned Text:")
print(" ".join(cleaned_tokens))

print("\nStemmed Text:")
print(" ".join(stemmed_tokens))

print("\nLemmatized Text:")
print(" ".join(lemmatized_tokens))

print("\nTotal Original Words:", len(tokens))
print("Total Removed Words:", len(removed_words))
print("Total Remaining Words:", len(cleaned_tokens))

print("\n======================================")
