# Model Card — Defence SLM Assistant

**System:** Defence SLM Assistant (project scaffold; version 0.2)

**Current model status:** The included runnable baseline is deterministic Python code (glossary + extractive sentence selection). No fine-tuned SLM weights are included. The LoRA script is a starter and has not been run.

**Intended use:** Offline assistance with public, non-sensitive procurement and policy documents: glossary-supported term expansion and source-grounded summaries.

**Out of scope:** Classified/restricted/confidential/leaked/export-controlled data; operational deployments, unit/personnel locations; weapons, munitions, explosives, propellants, warheads, targeting, fire-control, guidance, CBRN, offensive cyber; autonomous decisions.

**Base model / parameters:** Not applicable to the deterministic baseline. If trained, enter exact base model, revision, parameter count, licence, adapter details, quantisation, and training date.

**Training data:** None for the baseline. For a trained version, list source documents, dates, licences/terms, cleaning, deduplication, splits, and contamination checks.

**Evaluation:** No valid domain benchmark results claimed. Bundled 100 acronym records are synthetic smoke tests only. Enter measured exact-match, ambiguous exact-match, ROUGE/BERTScore, manually reviewed hallucination rate, peak GPU memory, and CPU tokens/sec after running the full protocol.

**Known failure modes:** Ambiguous acronyms; incomplete glossary; incorrect or stale definitions; PDF table/header/footer extraction; extractive summary omissions; SLM hallucinations; regex refusal bypasses and false positives; quantisation degradation.

**Human oversight:** Reviewer must verify expansions and every summary before use. The tool is not an authoritative procurement or operational decision system.

**AI assistance disclosure:** AI coding assistance was used to draft scaffold code and documentation. The submitting student must review, understand, test, and disclose the exact assistance used.
