# StopWords Removal Tool

A Python-based Natural Language Processing (NLP) application built with Streamlit that allows users to preprocess text and remove common stopwords for cleaner and more meaningful text analysis.

## Overview

Stopwords are commonly occurring words such as *is, the, are, an,* and *of* that often carry limited meaning in text analysis.

This project provides a simple interface for processing text and removing stopwords. It demonstrates fundamental NLP preprocessing techniques through a Python application.

## Features

- Text preprocessing and cleaning
- Stopword identification and removal
- Stopword management
- Stemming and Lemmatization
- Interactive user interface using Streamlit
- NLP testing and demonstration

## Technologies Used

- **Python** – Core programming language
- **Streamlit** – Interactive web application interface
- **Natural Language Processing (NLP)** – Text processing techniques

## Project Structure

```text
StopWords-Removal-Tool/
│
├── app.py
├── preprocessing.py
├── stopwords_manager.py
├── test_nlp.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/M-Yousaf7/StopWords-Removal-Tool.git
```

### 2. Navigate to the Project Directory

```bash
cd StopWords-Removal-Tool
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your default web browser.

## Running Tests

To run the NLP test file, use:

```bash
python test_nlp.py
```

## Purpose

The purpose of this project is to demonstrate the practical implementation of Natural Language Processing concepts, particularly text preprocessing and stopword removal, using Python.

## Author

**Muhammad Yousaf Khan**

Software Engineering Student

## License

This project is developed for educational and learning purposes.
