
import csv
from rouge_score import rouge_scorer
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

rouge = rouge_scorer.RougeScorer(
    ["rouge1", "rouge2", "rougeL"],
    use_stemmer=True
)

P, R, F1 = score(
    candidates,
    references,
    model_type="distilbert-base-uncased",
    lang="en",
    device="cpu",
    verbose=True
)

for i in range(len(references)):
    rouge_scores = rouge.score(references[i], candidates[i])

    print("\nItem:", item_ids[i])
    print("ROUGE-1:", round(rouge_scores["rouge1"].fmeasure, 4))
    print("ROUGE-2:", round(rouge_scores["rouge2"].fmeasure, 4))
    print("ROUGE-L:", round(rouge_scores["rougeL"].fmeasure, 4))
    print("BERTScore Precision:", round(P[i].item(), 4))
    print("BERTScore Recall:", round(R[i].item(), 4))
    print("BERTScore F1:", round(F1[i].item(), 4))



# Save evaluation results
with open("data/evaluation_results.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow([
        "item_id",
        "rouge1",
        "rouge2",
        "rougeL",
        "bertscore_precision",
        "bertscore_recall",
        "bertscore_f1"
    ])

    for i in range(len(references)):
        rouge_scores = rouge.score(references[i], candidates[i])

        writer.writerow([
            item_ids[i],
            round(rouge_scores["rouge1"].fmeasure, 4),
            round(rouge_scores["rouge2"].fmeasure, 4),
            round(rouge_scores["rougeL"].fmeasure, 4),
            round(P[i].item(), 4),
            round(R[i].item(), 4),
            round(F1[i].item(), 4)
        ])

print("\nEvaluation results saved to data/evaluation_results.csv")
