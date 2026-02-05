from pathlib import Path
import pandas as pd

raw = Path(__file__).parents[1]/"data/raw"
person = pd.read_csv(raw/"person.csv")
cond = pd.read_csv(raw/"condition_occurrence.csv")
drug = pd.read_csv(raw/"drug_exposure.csv")

DIAB = 201826

# cohort: people with diabetes condition
diab = cond[cond.condition_concept_id==DIAB][["person_id"]].drop_duplicates()
cohort = diab.merge(person, on="person_id", how="left").merge(drug, on="person_id", how="left")

# add age in 2022
cohort["age_2022"] = 2022 - cohort["year_of_birth"]

out = Path(__file__).parents[1]/"data/processed"
out.mkdir(parents=True, exist_ok=True)
cohort.to_csv(out/"diabetes_cohort.csv", index=False)

(Path(__file__).parents[1]/"report/summary.md").write_text(
    f"# OMOP Cohort Extraction\n\nDiabetes cohort N={cohort.person_id.nunique():,}\n"
)
print("✅ wrote data/processed/diabetes_cohort.csv")
