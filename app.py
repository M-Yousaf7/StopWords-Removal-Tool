
import streamlit as st
import pandas as pd

from preprocessing import (
    tokenize_text,
    stem_tokens,
    lemmatize_tokens
)

from stopwords_manager import remove_stopwords


# -----------------------------------
# Page Configuration
# -----------------------------------

st.set_page_config(
    page_title="Smart Stopword Removal Tool",
    page_icon="📝",
    layout="wide"
)


# -----------------------------------
# Application Header
# -----------------------------------

st.title("📝 Smart Stopword Removal Tool")

st.write(
    "An NLP-based application that removes unnecessary "
    "stopwords while preserving important words that "
    "can change sentence meaning."
)

st.divider()


# -----------------------------------
# Text Input
# -----------------------------------

st.subheader("1. Enter Your Text")

input_text = st.text_area(
    "Write or paste your text below:",
    height=180,
    placeholder="Example: The students are studying NLP and they are not wasting their time."
)


# -----------------------------------
# Processing Options
# -----------------------------------

st.subheader("2. Processing Options")

col1, col2 = st.columns(2)

with col1:
    apply_stemming = st.checkbox(
        "Apply Stemming",
        value=False
    )

with col2:
    apply_lemmatization = st.checkbox(
        "Apply Lemmatization",
        value=False
    )

custom_words_input = st.text_input(
    "Custom stopwords (separate words with commas):",
    placeholder="example, additional, unwanted"
)

analyze_button = st.button(
    "🚀 Analyze Text",
    type="primary",
    use_container_width=True
)


# -----------------------------------
# Text Processing
# -----------------------------------

if analyze_button:

    if not input_text.strip():
        st.warning("Please enter some text before analyzing.")

    else:
        # Step 1: Tokenization
        tokens = tokenize_text(input_text)

        # Exclude standalone punctuation from word statistics.
        word_tokens = [
            token for token in tokens
            if any(character.isalnum() for character in token)
        ]

        # Step 2: Custom stopwords
        custom_stopwords = [
            word.strip()
            for word in custom_words_input.split(",")
            if word.strip()
        ]

        # Step 3: Stopword removal
        cleaned_tokens, removed_words = remove_stopwords(
            word_tokens,
            custom_stopwords
        )

        # Step 4: Optional stemming
        stemmed_tokens = stem_tokens(cleaned_tokens)

        # Step 5: Optional lemmatization
        lemmatized_tokens = lemmatize_tokens(cleaned_tokens)

        # Select final output according to user options.
        final_tokens = cleaned_tokens

        if apply_stemming:
            final_tokens = stemmed_tokens

        if apply_lemmatization:
            final_tokens = lemmatized_tokens

        # Prepare output text.
        cleaned_text = " ".join(cleaned_tokens)
        final_text = " ".join(final_tokens)

        # -----------------------------------
        # Results
        # -----------------------------------

        st.divider()
        st.header("3. Analysis Results")

        # Word statistics
        st.subheader("Word Statistics")

        metric1, metric2, metric3, metric4 = st.columns(4)

        metric1.metric(
            "Original Words",
            len(word_tokens)
        )

        metric2.metric(
            "Removed Stopwords",
            len(removed_words)
        )

        metric3.metric(
            "Remaining Words",
            len(cleaned_tokens)
        )

        metric4.metric(
            "Final Words",
            len(final_tokens)
        )

        # Text comparison
        st.subheader("Before and After Comparison")

        result_col1, result_col2 = st.columns(2)

        with result_col1:
            st.markdown("**Original Text**")
            st.info(input_text)

        with result_col2:
            st.markdown("**Cleaned Text**")
            st.success(final_text)

        # Removed stopwords
        st.subheader("Removed Stopwords")

        if removed_words:
            st.write(", ".join(removed_words))
        else:
            st.write("No stopwords were removed.")

        # Token comparison
        st.subheader("Token Analysis")

        token_data = {
            "Original Tokens": word_tokens,
            "Cleaned Tokens": cleaned_tokens,
        }

        max_length = max(
            len(word_tokens),
            len(cleaned_tokens)
        )

        token_data["Original Tokens"] += [""] * (
            max_length - len(word_tokens)
        )

        token_data["Cleaned Tokens"] += [""] * (
            max_length - len(cleaned_tokens)
        )

        st.dataframe(
            pd.DataFrame(token_data),
            use_container_width=True
        )

        # Download results
        st.subheader("Download Your Results")

        report = f"""SMART STOPWORD REMOVAL TOOL

ORIGINAL TEXT:
{input_text}

CLEANED TEXT:
{cleaned_text}

FINAL PROCESSED TEXT:
{final_text}

REMOVED STOPWORDS:
{', '.join(removed_words)}

STATISTICS:
Original Words: {len(word_tokens)}
Removed Stopwords: {len(removed_words)}
Remaining Words: {len(cleaned_tokens)}
Final Words: {len(final_tokens)}
"""

        st.download_button(
            label="📥 Download Analysis Report",
            data=report,
            file_name="stopword_analysis.txt",
            mime="text/plain",
            use_container_width=True
        )
