
import csv
from rouge_score import rouge_scorer

CSV_FILE = "data/summary_eval_template.csv"

scorer = rouge_scorer.RougeScorer(
    ["rouge1", "rouge2", "rougeL"],
    use_stemmer=True
)

with open(CSV_FILE, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file, skipinitialspace=True)

    required = ["reference_summary", "model_summary"]

    if not reader.fieldnames or not all(
        field in reader.fieldnames for field in required
    ):
        raise ValueError(
            f"CSV headers are incorrect. Found: {reader.fieldnames}"
        )

    rows = list(reader)

if not rows:
    raise ValueError("No evaluation rows found in CSV.")

for row in rows:
    reference = (row["reference_summary"] or "").strip()
    generated = (row["model_summary"] or "").strip()

    if not reference or not generated:
        print(f"Skipping {row.get('item_id', 'unknown')}: missing summary")
        continue

    scores = scorer.score(reference, generated)

    print("\nItem:", row.get("item_id", "unknown"))
    print(f"ROUGE-1 F1: {scores['rouge1'].fmeasure:.4f}")
    print(f"ROUGE-2 F1: {scores['rouge2'].fmeasure:.4f}")
    print(f"ROUGE-L F1: {scores['rougeL'].fmeasure:.4f}")
