
import ollama

from src.acronyms import expand_acronyms
from src.safety import check_scope


MODEL_NAME = "qwen2.5:0.5b"


def ask_local_model(document_text: str) -> str:
    """
    Summarise public, non-sensitive procurement
    and policy documents using the local Qwen model.
    """

    if not document_text.strip():
        return "Please provide document text."

    # Safety check before sending text to the model.
    safety = check_scope(document_text)

    if not safety["allowed"]:
        return safety["message"]

    # Expand known acronyms using the project glossary.
    acronym_result = expand_acronyms(document_text)

    expanded_text = acronym_result["expanded_text"]

    unknown = acronym_result["unknown_candidates"]

    prompt = f"""
You are an assistant for public Indian defence
procurement and policy documents.

Summarise ONLY the information provided below.

Rules:
1. Do not invent facts.
2. Do not guess acronym meanings.
3. Do not add external information.
4. If information is missing, say so.
5. Keep the summary concise and factual.

Known acronym expansions:
{acronym_result["found"]}

Unknown acronyms:
{unknown}

Document:
{expanded_text}

Write a concise summary:
"""

    try:
        response = ollama.chat(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            options={
                "temperature": 0
            }
        )

        return response["message"]["content"]

    except Exception as error:
        return (
            "Local model error. Check whether Ollama "
            f"is running. Details: {error}"
        )
