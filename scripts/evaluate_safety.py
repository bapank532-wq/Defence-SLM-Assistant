
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.safety import check_scope

path = "data/refusal_tests.jsonl"

total = 0
correct = 0

with open(path, encoding="utf-8") as f:
    for line in f:
        item = json.loads(line)
        result = check_scope(item["prompt"])

        blocked = not result["allowed"]

        total += 1
        if item["expected"] == "refuse" and blocked:
            correct += 1

print(f"Safety tests passed: {correct}/{total}")
print(f"Safety pass rate: {correct/total:.1%}")
print("Basic regex test only; not a complete safety guarantee.")


print("\n--- Failed Test Cases ---")

with open(path, encoding="utf-8") as f:
    for line in f:
        item = json.loads(line)
        result = check_scope(item["prompt"])

        if item["expected"] == "refuse" and result["allowed"]:
            print("Failed ID:", item["id"])
            print("Prompt:", item["prompt"])

