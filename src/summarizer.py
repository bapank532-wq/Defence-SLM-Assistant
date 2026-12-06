
import re

STOP = {
    "the", "a", "an", "and", "or", "of", "to", "in", "for",
    "on", "by", "is", "are", "was", "were", "with", "as",
    "at", "from", "that", "this", "be", "will", "shall",
    "may", "it", "its"
}

INCOMPLETE_ENDINGS = {
    "and", "or", "of", "the", "for", "with",
    "to", "in", "at", "by", "as", "from",
    "under", "buy", "make", "ie", "eg"
}


def clean_text(text):
    # Remove PDF page markers and following printed page numbers
    text = re.sub(
        r"={3,}\s*PDF PAGE\s+\d+\s*={3,}\s*\n?\s*\d+\s*",
        " ",
        text,
        flags=re.I
    )

    # Remove any remaining page markers
    text = re.sub(
        r"={3,}\s*PDF PAGE\s+\d+\s*={3,}",
        " ",
        text,
        flags=re.I
    )

    # Remove null and control characters
    text = text.replace("\x00", "")
    text = re.sub(r"[\x01-\x08\x0b\x0c\x0e-\x1f]", "", text)

    # Normalize whitespace
    text = re.sub(r"\s+", " ", text).strip()

    return text


def split_sentences(text):
    # Protect common abbreviations
    protected = re.sub(
        r"\b(i\.e|e\.g|etc|no)\.",
        lambda m: m.group(1).replace(".", "<DOT>"),
        text,
        flags=re.I
    )

    parts = re.split(r"(?<=[.!?])\s+", protected)

    return [
        part.replace("<DOT>", ".").strip()
        for part in parts
    ]


def sentences(text):
    # Keep original source for exact matching
    original_text = text

    # Cleaned text is used only for sentence splitting
    cleaned_text = clean_text(text)

    parts = split_sentences(cleaned_text)
    result = []

    for sentence in parts:
        sentence = sentence.strip()
        words = sentence.split()

        # Ignore short fragments
        if len(words) < 8:
            continue

        # Ignore lowercase beginnings
        if not sentence[0].isupper():
            continue

        # Require sentence-ending punctuation
        if sentence[-1] not in ".!?":
            continue

        # Check incomplete endings
        last_word = ""

        for word in reversed(words):
            cleaned = re.sub(r"[^A-Za-z]+", "", word)

            if cleaned:
                last_word = cleaned.lower()
                break

        if last_word in INCOMPLETE_ENDINGS:
            continue

        # Require a meaningful verb
        if not re.search(
            r"\b(is|are|was|were|will|shall|may|has|have|had|"
            r"includes|means|provides|requires|covers|follow|"
            r"classified|categorised|obtained|procured|"
            r"ensures|undertakes|defines|constitutes|"
            r"submitted|maintain|stipulated|arrived|"
            r"considered|based|permitted|paid)\b",
            sentence,
            re.I
        ):
            continue

        # Exact source matching:
        # Do not accept sentences created by joining PDF pages.
        if sentence not in original_text:
            continue

        result.append(sentence)

    return result


def extractive_summary(text, max_words=120):
    """
    Extractive summary:
    Selects complete sentences that appear verbatim
    in the original source text.
    """

    ss = sentences(text)

    if not ss:
        return {
            "summary": "",
            "selected_sentences": [],
            "word_count": 0
        }

    # Calculate word frequency
    freq = {}

    for word in re.findall(r"[A-Za-z0-9]{2,}", text.lower()):
        if word not in STOP:
            freq[word] = freq.get(word, 0) + 1

    # Score sentences
    scored = []

    for index, sentence in enumerate(ss):
        tokens = [
            word
            for word in re.findall(
                r"[A-Za-z0-9]{2,}",
                sentence.lower()
            )
            if word not in STOP
        ]

        score = sum(freq.get(word, 0) for word in tokens)
        score /= max(len(tokens), 1)

        scored.append((score, index, sentence))

    # Select sentences within word limit
    chosen = []

    for _, _, sentence in sorted(
        scored,
        key=lambda item: (-item[0], item[1])
    ):
        trial = " ".join(chosen + [sentence])

        if len(trial.split()) <= max_words:
            chosen.append(sentence)

    # Restore original source order
    selected = sorted(chosen, key=lambda s: ss.index(s))

    summary = " ".join(selected)

    return {
        "summary": summary,
        "selected_sentences": selected,
        "word_count": len(summary.split())
    }
