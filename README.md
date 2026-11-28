# Ticket Trigger – Structured Complaint Triage

## Overview
A complaint-triage project that extracts equipment names, urgency levels and hospital names from free-text equipment complaints and converts them into structured output.

## Features
- Extract equipment names from complaints.
- Classify complaint urgency as low, medium or high.
- Extract hospital names when available.
- Validate structured output using Pydantic.
- Evaluate predictions against a CSV dataset.
- Generate an accuracy report in CSV format.

## Tech Stack
- Python
- Pydantic
- CSV
- Regular expressions

## Project Structure
- `triager.py` – complaint processing and evaluation
- `schema.py` – Pydantic data validation schema
- `data/complaints.csv` – sample evaluation dataset
- `prompts/` – prompt drafts
- `accuracy.csv` – evaluation results
- `requirements.txt` – dependencies

## Evaluation
The project was tested using 20 sample complaints and 60 expected fields (equipment, urgency and hospital).

- Correct fields: 60/60
- Mock field accuracy: 100%

## Implementation Note
Due to API access limitations, the evaluation was performed using a rule-based mock implementation rather than a live LLM. The accuracy represents rule-based performance on the prepared dataset and is not a real LLM benchmark.

## Learning Outcomes
- Structured data validation using Pydantic.
- Prompt engineering concepts.
- CSV processing and evaluation.
- Rule-based text extraction.
- Debugging and improving prediction logic.

