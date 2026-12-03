"""Funniest late excuse, one sentence.

This entry builds a single-sentence excuse for being late and writes
it to ``entry.txt`` inside the output directory.  The wording itself
is fixed by the competition brief; the code around it only assembles
the sentence from its parts, checks it against the competition gate
(1 to 199 characters, exactly one sentence), and writes it out.

Standard library only.  No network access, no randomness, no clock
reads: the same input always produces the same file, byte for byte.
"""

import os
from pathlib import Path

# The entry text, kept as one literal so nothing can drift from it.
EXCUSE_TEXT = (
    "Sorry I'm late, a seagull snatched my meeting notes off the "
    "balcony and I spent forty minutes chasing it over three "
    "rooftops until it traded them back for half my sandwich."
)

# Competition gate for entry.txt: 1 to 199 characters, one sentence.
MIN_CHARS = 1
MAX_CHARS = 199
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def _sentence_fragments():
    """Return the excuse split at its natural clauses.

    Splitting the literal into clauses keeps the assembly explicit:
    the opener, the snatch, the chase, and the trade.  Joining them
    with single spaces reproduces the fixed text exactly.
    """
    return [
        "Sorry I'm late,",
        "a seagull snatched my meeting notes off the balcony",
        "and I spent forty minutes chasing it over three rooftops",
        "until it traded them back for half my sandwich.",
    ]


def _assemble_excuse():
    """Join the clauses into the single entry sentence."""
    joined = " ".join(_sentence_fragments())
    if joined != EXCUSE_TEXT:
        raise ValueError("assembled excuse does not match the fixed text")
    return joined


def _count_sentence_stops(text):
    """Count sentence-ending marks in the text."""
    return sum(text.count(mark) for mark in (".", "!", "?"))


def _has_single_sentence(text):
    """True when the text holds exactly one sentence.

    A sentence is counted by its ending mark, so a text with one
    full stop, exclamation, or question mark and no other such mark
    passes; anything else fails the one-sentence rule.
    """
    return _count_sentence_stops(text) == 1


def _check_gate(text):
    """Self-check the excuse against the competition gate.

    Raises ValueError with a plain reason when any rule fails:
    length outside 1 to 199 characters, not exactly one sentence,
    or a missing final full stop.
    """
    size = len(text)
    if size < MIN_CHARS or size > MAX_CHARS:
        raise ValueError(
            "excuse is %d characters, outside the %d to %d gate"
            % (size, MIN_CHARS, MAX_CHARS)
        )
    if not _has_single_sentence(text):
        raise ValueError("excuse must be exactly one sentence")
    if not text.endswith("."):
        raise ValueError("excuse must end with a full stop")
    if text != text.strip():
        raise ValueError("excuse must not have leading or trailing space")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line with no line breaks")
    if "  " in text:
        raise ValueError("excuse must not contain double spaces")
    if not text.startswith("Sorry I'm late,"):
        raise ValueError("excuse must open with the agreed apology")
    return text


def _resolve_output_dir():
    """Return the output directory, honouring MAKEFUN_OUTPUT_DIR."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    return Path(chosen)


def _write_verified(text, target):
    """Write the text to target, then read it back and confirm it."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    on_disk = target.read_text(encoding="utf-8")
    if on_disk != text:
        raise ValueError("written file does not match the checked text")
    return target


def main():
    """Assemble, gate-check, and write the one-sentence excuse."""
    excuse = _check_gate(_assemble_excuse())
    target = _resolve_output_dir() / OUTPUT_FILENAME
    written = _write_verified(excuse, target)
    print("wrote %s (%d characters, one sentence)" % (written, len(excuse)))


if __name__ == "__main__":
    main()
