from pathlib import Path
import numpy as np, pandas as pd

np.random.seed(13)
n=4000

person = pd.DataFrame({
    "person_id": range(1,n+1),
    "year_of_birth": np.random.randint(1935, 2005, n),
    "gender_concept_id": np.random.choice([8507, 8532], n), # M/F (toy)
})
# condition_occurrence: concept ids (toy)
dx_concepts = {"diabetes":201826, "htn":320128, "ckd":46271022}
rows=[]
for pid in person.person_id:
    for name,cid in dx_concepts.items():
        p = 0.10 + 0.15*(name=="htn")
        if np.random.rand() < p:
            rows.append([pid, cid, "2022-01-01"])
cond = pd.DataFrame(rows, columns=["person_id","condition_concept_id","condition_start_date"])

# drug_exposure: A/B
drug_rows=[]
for pid in person.person_id:
    if np.random.rand() < 0.35:
        drug_rows.append([pid, 1111, "2022-02-01"]) # A
    elif np.random.rand() < 0.35:
        drug_rows.append([pid, 2222, "2022-02-01"]) # B
drug = pd.DataFrame(drug_rows, columns=["person_id","drug_concept_id","drug_exposure_start_date"])

out = Path(__file__).parents[1]/"data/raw"
out.mkdir(parents=True, exist_ok=True)
person.to_csv(out/"person.csv", index=False)
cond.to_csv(out/"condition_occurrence.csv", index=False)
drug.to_csv(out/"drug_exposure.csv", index=False)
print("✅ wrote OMOP-like tables")
