# LLM Tokenizer Comparison

## Overview

This project demonstrates how different Large Language Model (LLM) tokenizers process and tokenize the same input text. Using the Hugging Face Transformers library, it compares the tokenization strategies of multiple pretrained models, highlighting differences in vocabulary, token splitting, handling of special characters, Unicode text, whitespace, and programming syntax.

The project helps understand how various transformer models represent text before it is passed to a language model.

---

## Features

* Tokenize text using pretrained Hugging Face tokenizers
* Compare tokenization across multiple LLMs
* Display vocabulary size for each tokenizer
* Visualize tokens using colored terminal output
* Explore handling of:

  * Uppercase and lowercase text
  * Unicode characters
  * Emojis
  * Numbers
  * Mathematical expressions
  * Programming keywords
  * Tabs and whitespace
  * Special symbols

---

## Models Compared

The project supports the following pretrained tokenizers:

* BERT Base Cased (`bert-base-cased`)
* BERT Base Uncased (`bert-base-uncased`)
* GPT-4 Tokenizer (`Xenova/gpt-4`)
* GPT-2 (`gpt2`)
* Flan-T5 Small (`google/flan-t5-small`)
* StarCoder2 15B (`bigcode/starcoder2-15b`)
* Phi-3 Mini 4K Instruct (`microsoft/Phi-3-mini-4k-instruct`)
* Qwen2 Vision Language (`Qwen/Qwen2-VL-7B-Instruct`)

---

## Project Structure

```
LLM-Tokenizer-Lab/
│
├── src/
│   ├── main.py
│   └── helper.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/LLM-Tokenizer-Lab.git
cd LLM-Tokenizer-Lab
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate the environment:

**Windows**

```bash
.venv\Scripts\activate
```

**Linux/macOS**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Project

Run the main program:

```bash
python src/main.py
```

The program downloads the tokenizer (if necessary), tokenizes the sample text, displays the vocabulary size, and prints color-coded tokens for comparison.

---

## Sample Input

```
English and CAPITALIZATION
🎵 鸟
show_tokens False None elif == >= else: two tabs:"    " Three tabs: "       "
12.0*50=600
```

---

## Technologies Used

* Python 3.x
* Hugging Face Transformers
* Pretrained Tokenizers
* VS Code

---

## Learning Outcomes

By completing this project, you will learn:

* What tokenization is
* How transformer models convert text into tokens
* Differences between tokenizer vocabularies
* How various LLMs process the same input differently
* How Hugging Face AutoTokenizer works

---

## Requirements

* Python 3.9 or later
* transformers
* torch (optional, depending on the models used)

Install manually if required:

```bash
pip install transformers torch
```

---

## Author

**Aasrith Chowdary**

GitHub: https://github.com/peddamuriaasrith-cyber

