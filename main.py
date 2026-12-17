"""A tiny resignation letter from a household cat who has had enough.

The joke is built like a formal workplace notice, except every complaint
belongs to a cat: a dawn feeding ritual replaced by a machine, a robot
vacuum treated like the favoured employee, and affection still expected
for free. Keeping the whole grievance in one polished line makes the
contrast between the stiff opening and the petty details land quickly.
"""

import os
from pathlib import Path


ENTRY = (
    "Dear Management, I resign: you replaced my 5:47 a.m. breakfast yowl "
    "with an automatic feeder, promoted the Roomba over me, and still "
    "expect free lap-warming."
)

REQUIRED_PHRASES = (
    "5:47 a.m.",
    "automatic feeder",
    "Roomba",
    "free lap-warming",
)


def count_words(text):
    """Return how many whitespace-separated words the entry contains."""
    return len(text.split())


def validate_entry(text):
    """Check the entry against the contest gate and its own punchlines."""
    assert isinstance(text, str), "entry must be text"
    assert text == text.strip(), "entry must not have outer whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert count_words(text) <= 25, "entry must use at most 25 words"
    assert text.startswith("Dear Management, I resign:"), "formal opening missing"
    assert text.endswith("free lap-warming."), "closing grievance missing"
    for phrase in REQUIRED_PHRASES:
        assert phrase in text, f"missing key phrase: {phrase}"
    return text


def output_directory():
    """Resolve the destination folder, honouring the runner override."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    folder = Path(configured).expanduser()
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def write_entry(text, folder):
    """Persist the validated line with exactly one trailing newline."""
    destination = folder / "entry.txt"
    destination.write_text(text + "\n", encoding="utf-8")
    return destination


def unique_word_count(text):
    """Count distinct words, ignoring case and trailing punctuation."""
    cleaned = {word.strip(".,:;!?").lower() for word in text.split()}
    cleaned.discard("")
    return len(cleaned)


def grievance_summary(text):
    """Summarise which complaints survived validation, for the run log."""
    labels = {
        "5:47 a.m.": "dawn-yowl-replaced",
        "automatic feeder": "feeder-installed",
        "Roomba": "roomba-promoted",
        "free lap-warming": "unpaid-lap-duty",
    }
    found = [label for phrase, label in labels.items() if phrase in text]
    assert len(found) == len(labels), "every grievance must be present"
    assert unique_word_count(text) >= 20, "entry wording is too repetitive"
    return "+".join(found)


def main():
    entry = validate_entry(ENTRY)
    summary = grievance_summary(entry)
    destination = write_entry(entry, output_directory())
    print(
        f"characters={len(entry)} words={count_words(entry)} "
        f"unique={unique_word_count(entry)} grievances={summary} "
        f"path={destination}"
    )


if __name__ == "__main__":
    main()
