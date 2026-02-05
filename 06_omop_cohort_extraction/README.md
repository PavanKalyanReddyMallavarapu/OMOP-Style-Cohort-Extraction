# Project 6 — OMOP-Style Data Model + Cohort Extraction

Generate toy OMOP-like tables (person, condition_occurrence, drug_exposure) and extract a diagnosis-based cohort with derived variables.

## How to run
```bash
pip install -r requirements.txt
python src/00_generate_omop_like_tables.py
python src/01_extract_diabetes_cohort.py
```

## Outputs
- `outputs/tables/`
- `outputs/figures/`
- `report/`
