# Defence SLM Assistant (document-only)

A reproducible project scaffold for the Promact Small Language Models — Defence assignment.

## Scope and safety
This project is limited to public, non-sensitive Indian defence procurement/policy documents and document assistance. It must not ingest classified, restricted, confidential, leaked, export-controlled, operational, personnel-location, weapons, munitions, explosives, propellant, warhead, targeting, guidance, CBRN, or offensive-cyber material. The refusal tests check broad out-of-scope requests without providing harmful instructions.

## Current implementation status
- Working deterministic baseline: conservative glossary lookup + extractive source-sentence summariser.
- PDF text extraction with page markers.
- Offline Streamlit demo.
- 100 synthetic acronym test records (for pipeline smoke testing only; **not** a valid final domain test set).
- 25 safety/refusal test prompts.
- Evaluation harness for rule baseline and manual annotation fields.
- Optional local-model inference and LoRA training starter.
- Report/model-card templates.

**Not yet completed:** public-source corpus collection and licence verification, domain-reviewed labels, a genuinely held-out test set, model fine-tuning, 7B–14B baseline execution, quantisation, GPU-memory measurement, CPU tokens/sec measurement, and expert review of summary hallucinations. Do not claim these have been completed.

## Install and run
Python 3.10+ recommended.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Offline baseline requires no API key and makes no network calls at runtime. Install optional ML dependencies separately only when preparing a local model:
```bash
pip install -r requirements-ml.txt
```

## CLI
```bash
python -m src.pipeline --text "The AoN was accorded for the procurement proposal."
python -m src.pipeline --pdf public_document.pdf
python scripts/evaluate_rules.py
python -m unittest discover -s tests -v
```

## Repository map
- `app.py`: local Streamlit demo
- `src/acronyms.py`: conservative context-aware glossary matching
- `src/summarizer.py`: extractive summary, capped at 120 words
- `src/safety.py`: document-assistance scope gate
- `src/pdf_utils.py`: PDF extraction and basic header/footer cleanup hooks
- `src/pipeline.py`: orchestration
- `data/glossary.json`: editable seed glossary; every entry requires source verification
- `data/test_acronyms.jsonl`: 100 synthetic smoke tests, not final evaluation data
- `data/refusal_tests.jsonl`: 25 safety tests
- `data/source_register.csv`: provenance register
- `data/summary_eval_template.csv`: manual summary annotation template
- `scripts/evaluate_rules.py`: rule-baseline evaluation
- `scripts/benchmark_local_model.py`: local model benchmark utility
- `train_lora.py`: LoRA SFT starter
- `REPORT.md`, `MODEL_CARD.md`: submission drafts

## Data collection and provenance
Use only the public sources named in the assignment. For every downloaded file, add a row to `data/source_register.csv` with source name, exact URL, download date, licence/terms, filename, SHA-256, and cleaning notes. Check each website's terms and robots.txt before automated collection; do not bypass access controls. Store raw files separately from cleaned text. Deduplicate exact and near-duplicate passages. Keep train/dev/test splits document-disjoint, not merely row-disjoint.

The seed glossary is illustrative. Verify each expansion against DAP 2020 or another permitted primary source and record the page/section. Do not treat the seed glossary as authoritative.

## Evaluation protocol
The final report must show:
1. Rule/retrieval baseline (this repository).
2. Chosen base SLM, no fine-tuning (<=1.5B parameters; e.g. an allowed model).
3. Open 7B–14B instruct baseline, no fine-tuning.

For Task 1 report overall exact-match accuracy and ambiguous-case exact-match accuracy separately. Include per-term errors and false expansions. For Task 2 report ROUGE or BERTScore against human reference summaries and a manually reviewed hallucination rate. Define a hallucination as at least one factual claim in the generated summary that is not supported by the source passage. Keep an annotation log and use two reviewers if possible.

The bundled 100 cases are generated smoke tests and must not be presented as the required independent, domain-labelled test set. Replace/augment them with 100 reviewed cases from permitted public documents. Ensure test documents do not appear in training data; document the check in the report.

## Model training
`train_lora.py` is a starter, not a completed training run. Select an allowed base model, inspect its licence, prepare `data/train.jsonl` from clean public text and supervised examples, then train on Colab/Kaggle/AIKosh. Never train on the test set. Save adapter, tokenizer, exact base-model revision, package versions, training config, and logs. Measure actual peak GPU memory and CPU throughput on named hardware.

## Before submission
- [ ] Verify glossary expansions against primary sources and fill provenance register.
- [ ] Collect and clean 20–80 MB of allowed text, or report honestly if not achieved.
- [ ] Create a domain-reviewed 100-item held-out test set with labelling notes.
- [ ] Make train/dev/test document-disjoint and record SHA-256 overlap checks.
- [ ] Train and save an allowed <=1.5B SLM adapter (or clearly submit a partial result).
- [ ] Run all three baselines on the same test set.
- [ ] Measure GPU memory <=8GB, CPU tokens/sec, and quantisation quality impact.
- [ ] Run 25 refusal prompts and report failures.
- [ ] Capture an offline demo and complete report/model card.
- [ ] Be able to explain every submitted code section.
