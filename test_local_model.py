
from src.local_model import ask_local_model

text = """
The procurement proposal received Acceptance of Necessity (AoN).
The Ministry reviewed the proposal for further processing.
"""

result = ask_local_model(text)

print("\n===== QWEN MODEL OUTPUT =====\n")
print(result)
