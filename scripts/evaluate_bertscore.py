
import csv
from bert_score import score

CSV_FILE = "data/summary_eval_template.csv"

references = []
candidates = []
item_ids = []

with open(CSV_FILE, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        reference = (row["reference_summary"] or "").strip()
        candidate = (row["model_summary"] or "").strip()

        if reference and candidate:
            references.append(reference)
            candidates.append(candidate)
            item_ids.append(row.get("item_id", "unknown"))

if not references:
    raise ValueError("No valid summaries found in CSV.")

P, R, F1 = score(
    candidates,
    references,
    model_type="distilbert-base-uncased",
    lang="en",
    device="cpu",
    verbose=True
)

for i, item_id in enumerate(item_ids):
    print("\nItem:", item_id)
    print(f"BERTScore Precision: {P[i].item():.4f}")
    print(f"BERTScore Recall:    {R[i].item():.4f}")
    print(f"BERTScore F1:        {F1[i].item():.4f}")
