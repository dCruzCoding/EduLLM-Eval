
# EduLLM-Eval

**A reproducible Python framework for evaluating LLM-based mathematical reasoning assessment.**

## Overview

EduLLM-Eval is an experimental framework designed to investigate how prompt design influences the accuracy and consistency of Large Language Model (LLM) evaluations of students' mathematical reasoning.

The project compares two prompting strategies using a synthetic dataset of 15 mathematical reasoning responses, evaluated under two experimental conditions with three repeated runs per condition.

## Research Question

Can prompt design influence the accuracy and consistency of LLM-based scoring of students' mathematical reasoning responses?

## Experimental Design

Two prompting conditions are compared:

- **Condition A — General prompt:** Uses general instructions to assess students' mathematical reasoning.
- **Condition B — Rubric-based prompt:** Uses the same general instructions, supplemented with an explicit scoring rubric and additional evaluation criteria.

The experiment uses:
- 15 synthetic mathematical reasoning responses.
- A scoring scale from 0 to 3.
- 3 repeated evaluations per item and condition.
- 90 total evaluations.
- Gemini 3.5 Flash Lite as the evaluation model.

## Evaluation Metrics

The analysis includes:

- Mean Absolute Error (MAE).
- Exact agreement.
- Adjacent agreement.
- Quadratic weighted Cohen's kappa.
- Run-to-run variability.

## Main Results

| Metric | Condition A | Condition B |
|---|---:|---:|
| MAE | 0.1778 | 0.1333 |
| Exact Agreement | 82.22% | 86.67% |
| Adjacent Agreement | 100% | 100% |
| Weighted Kappa | 0.9336 | 0.9493 |
| Run-to-run Variability | 0.0770 | 0.0000 |

The rubric-based prompt showed slightly better descriptive performance across the main agreement metrics and lower observed run-to-run variability.

However, both prompting conditions presented difficulties with specific responses, including arithmetic errors and ambiguous borderline cases.

## Methodological Review

The project also includes an item-level analysis and a methodological review of disagreements between model predictions and reference annotations.

One identified issue concerns the operational distinction between scores 0 and 1, highlighting the importance of clear and observable scoring criteria.

## Project Structure

```text
EduLLM-Eval/
├── config/
├── data/
├── notebooks/
├── prompts/
├── results/
├── src/
├── tests/
├── requirements.txt
├── README.md
└── LICENSE
```

## Technologies

- Python
- Gemini API
- Pandas and NumPy
- SciPy and scikit-learn
- Matplotlib
- Jupyter Notebook
- Git and GitHub

## Reproducibility

Install the dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root containing your Gemini API credentials:

```env
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Run the experiment:

```bash
python -m src.experiment_runner
```

The experiment runner supports resuming incomplete evaluations. Existing results are preserved unless the reset option is explicitly enabled.

## Limitations

This is a methodological demonstration, not a validated educational assessment system.

Key limitations include:
- A small synthetic dataset of 15 responses.
- Reference annotations that have not been validated by independent human raters.
- Evaluation using a single LLM.
- Only three repeated runs per condition.
- Descriptive results that do not establish statistical significance or generalizability.

## Reports

The repository includes detailed reports presenting the experimental results, item-level findings, methodological review, limitations, and conclusions.

## Author

**EduLLM-Eval** — Experimental project on LLM evaluation and mathematical reasoning assessment.
