# Josh Talks AI Researcher Intern - Speech & Audio Assignment

This repository contains the completed task scripts and reports for the Josh Talks AI Researcher Internship assignment. The tasks span ASR data preprocessing, fine-tuning modeling theory, algorithmic text normalization, Devanagari spell-checking heuristics, and dynamic lattice-based evaluation metrics.

## Prerequisites

Ensure you have Python 3.8+ installed. You will need to install the following dependencies before running the scripts:

```bash
pip install pandas openpyxl transformers datasets evaluate numpy requests accelerate
```

## Running the Project

### Question 1: Data Prep & Fine-tuning
This script demonstrates the preprocessing data pipeline (parsing and formatting standard GCP URLs) and setting up an active `Seq2SeqTrainer` using Hugging Face's `transformers` for the `openai/whisper-small` speech-to-text model.

**To Run:**
```bash
python q1_finetune.py
```
*Note: Since full model fine-tuning requires 10+ hours on a GPU, the script mocks network responses for inactive Google Storage URLs and bypasses the final `trainer.train()` loop. Please read `Q1_Report.md` for the Error Taxonomy and proposed theoretical fixes.*

### Question 2: Cleanup Pipeline
This script runs a post-ASR text cleanup pipeline testing two distinct functions:
1. **Number Normalization:** Converts spoken Hindi compound numbers ("तीन सौ चौवन") into exact digits (`354`), whilst forcefully protecting spoken idioms like "दो-चार".
2. **English Word Detection:** Accurately detects conversational English words written in Devanagari script and properly tags them as `[EN]word[/EN]`.

**To Run:**
```bash
python q2_cleanup.py
```
*Expect terminal output showing the original Input strings explicitly compared to the formatted Output strings.*

### Question 3: Spelling Classification
This script ingests an Excel sheet containing 177,500 unique conversational Hindi words. It applies highly strict, negative Devanagari phonotactic regex heuristics (e.g. checking for trailing halants or consecutive vowel matras) to classify whether the transcribed string is structurally "correct" or "incorrect".

**To Run:**
```bash
python q3_spelling.py
```
*It generates the comprehensive `Q3_Spelling_Results.xlsx` spreadsheet alongside `Q3_Report.md`, detailing the false-positive/negative breakpoints of a dictionary-less approach.*

### Question 4: Lattice Approach (WER Evaluation)
This script demonstrates the mathematical reduction in Word Error Rate by trusting multiple model agreements over a potentially flawed rigid human reference string. It utilizes a custom Bag-of-Words Levenshtein dynamic programming match matrix to simulate an aligned Lattice/Confusion Bin.

**To Run:**
```bash
python q4_lattice_wer.py
```
*It evaluates `Question 4.xlsx` and outputs the Standard WER alongside the dynamically weighted Lattice WER for all models, demonstrating a 1% to 3.5% algorithmic reduction in unfair error penalization.*
