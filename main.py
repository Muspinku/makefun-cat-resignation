"""The Cat's One-Line Resignation Letter: one formal feline memo.

The cat has been replaced by an automatic feeder, outranked by the
Roomba, and is still expected to warm a lap for free. That is not a
job any self-respecting house cat keeps.
"""

import os

ENTRY = (
    "Dear Management, I resign: you replaced my 5:47 a.m. breakfast "
    "yowl with an automatic feeder, promoted the Roomba over me, and "
    "still expect free lap-warming."
)

GATE_MAX_CHARS = 200
GATE_MAX_WORDS = 25


def check_entry() -> None:
    """Fail loudly if the resignation ever breaks the gate."""
    assert 1 <= len(ENTRY) <= GATE_MAX_CHARS, len(ENTRY)
    assert len(ENTRY.split()) <= GATE_MAX_WORDS, len(ENTRY.split())
    assert "\n" not in ENTRY
    for grievance in ("5:47 a.m.", "automatic feeder", "Roomba",
                      "free lap-warming"):
        assert grievance in ENTRY, grievance
    assert ENTRY.startswith("Dear Management, I resign:")
    assert ENTRY.endswith("free lap-warming.")


def main() -> None:
    check_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    words = len(ENTRY.split())
    print(f"wrote {len(ENTRY)} characters, {words} words to {path}")


if __name__ == "__main__":
    main()
