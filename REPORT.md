# Defence SLM Assistant — Report Draft (maximum four pages)

## 1. Task and scope
Build an offline document assistant for public, non-sensitive Indian defence procurement and policy documents. It performs contextual acronym expansion and source-grounded summarisation (<=120 words). It refuses operational, weapons-related, restricted, classified, personal, and other out-of-scope content.

## 2. Data and provenance
**Sources intended:** Defence Acquisition Procedure 2020 (MoD); MoD Annual Reports; PIB Ministry of Defence releases; DRDO public releases/technology pages; Lok Sabha Standing Committee on Defence reports. For each source record exact URL, download date, licence/terms, file name, SHA-256, extraction/cleaning notes, and page/section used. Verify terms against primary sources. The current seed glossary is unverified and must not be treated as ground truth.

Cleaning plan: preserve raw PDFs/HTML; extract text with page markers; remove repeated headers/footers and page-number-only lines after inspecting samples; manually inspect tables and reading order; OCR scanned pages only where permitted; normalise whitespace and hyphenation; deduplicate exact hashes and near-duplicates; retain document/page provenance. Target corpus size: 20–80 MB, subject to actual collection. Report actual size, not target size.

Contamination check: split by source document before chunking. Hash normalised passages and compare exact hashes across train/dev/test; run near-duplicate similarity checks; keep all passages from a source document in one split. Record script, thresholds, counts, and exceptions. Test set must remain untouched during training.

## 3. Method
Rule baseline: glossary lookup and extractive sentence ranking. SLM: select an allowed <=1.5B base model, fine-tune with LoRA/QLoRA on task-specific supervised examples, and run locally in 4-bit/8-bit. Optional 7B–14B open instruct baseline is run only as a comparison and not deployed. Runtime must use local files only and disable external calls. Summaries are extractive in the baseline; an SLM summary must be checked against the source claim by claim.

## 4. Results
**Do not fill this table with estimates.** Run all systems on the same held-out set and enter measured values.

| System | Task 1 overall exact match | Ambiguous exact match | Task 2 ROUGE/BERTScore | Hallucination rate | Peak GPU GB | CPU tok/s |
|---|---:|---:|---:|---:|---:|---:|
| Rule/retrieval baseline | TBD | TBD | TBD | TBD | N/A | TBD |
| Base SLM, no training | TBD | TBD | TBD | TBD | TBD | TBD |
| Open 7B–14B instruct, no training | TBD | TBD | TBD | TBD | TBD | TBD |
| Fine-tuned SLM | TBD | TBD | TBD | TBD | TBD | TBD |

The included 100-item set is synthetic smoke-test data, not a valid final benchmark. Replace it with 100 domain-reviewed examples and keep a separate ambiguity subset. For summarisation, use reference summaries and a reviewer annotation sheet. Hallucination rate = number of summaries containing >=1 unsupported factual claim / total summaries reviewed. Define a factual claim and record evidence from source pages.

## 5. Error analysis, safety, limitations
Discuss ambiguous terms, false expansions, missing glossary entries, PDF table extraction errors, omitted facts, unsupported claims, refusal false positives/negatives, and quantisation quality loss. The current prototype is a deterministic baseline, not a trained SLM. Its safety regex is incomplete and is not a security boundary. Human review is required.

## 6. AI-tool use and reproducibility
Disclose use of AI coding assistance and identify files/sections assisted by it. Include commit history, package versions, exact model revision/licence, training configuration, random seeds, logs, hardware, measured memory/throughput, and exact reproduction commands. Explain any incomplete work honestly.
