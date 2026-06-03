# Discharge Summary Agent

## Overview

This project is an AI-powered discharge summary processing agent that extracts structured clinical information from discharge summary PDFs.

The system uses OCR, rule-based extraction, validation, conflict detection, and trace logging to generate structured outputs.

---

## Features

### PDF Processing

* Reads discharge summary PDFs
* Handles scanned documents using OCR

### Information Extraction

* Diagnosis Extraction
* Pending Result Detection
* Discharge Condition Extraction
* Medication Extraction

### Validation

* Missing Field Detection
* Conflict Detection

### Observability

* Trace Logging
* Action History Tracking

### Outputs

* summary.txt
* trace.json
* final_output.json

---

## Architecture

Patient PDF
↓
OCR Engine (Tesseract)
↓
Text Extraction
↓
Information Extraction
↓
Validator
↓
Conflict Detector
↓
Summary Generator
↓
Output Files

---

## Project Structure

discharge-summary-agent

├── agent

├── tools

├── sample_data

├── outputs

├── main.py

├── requirements.txt

└── README.md

---

## Installation

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

---

## Run

```bash
python main.py
```

---

## Output Files

### summary.txt

Human-readable discharge summary.

### trace.json

Execution trace for debugging and auditing.

### final_output.json

Structured clinical information.

---

## Limitations

* OCR quality depends on scan quality.
* Medication extraction may contain OCR artifacts.
* Conflict detection currently uses rule-based logic.

---

## Future Improvements

* Gemini-powered validation
* Better medication normalization
* Multi-document conflict detection
* FHIR-compliant output
