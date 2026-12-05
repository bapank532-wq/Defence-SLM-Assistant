import json
from src.acronyms import expand_acronyms
path="data/test_acronyms.jsonl"
total=correct=amb_total=amb_correct=0
with open(path,encoding="utf-8") as f:
 for line in f:
  x=json.loads(line); r=expand_acronyms(x["input"])
  ok=any(z["term"]==x["expected_term"] and z["expansion"]==x["expected_expansion"] for z in r["found"])
  total+=1; correct+=ok
  if x["ambiguous_case"]: amb_total+=1; amb_correct+=ok
print(f"Rule baseline overall exact match: {correct}/{total} = {correct/total:.1%}")
print(f"Ambiguous subset exact match: {amb_correct}/{amb_total} = {amb_correct/amb_total:.1%}")
print("Synthetic test only. Do not report as final domain benchmark.")
