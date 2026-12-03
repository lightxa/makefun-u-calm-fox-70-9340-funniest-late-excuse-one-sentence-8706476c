"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting to
/output/entry.txt. Stdlib only, deterministic, no network.
"""

from pathlib import Path

# One original sentence: an absurd cause (a seagull stealing the meeting
# notes), concrete detail (three rooftops, half a sandwich), spoken rhythm,
# and the twist landing at the very end.
EXCUSE = (
    "Sorry I'm late, a seagull snatched my meeting notes off the balcony "
    "and I spent forty minutes chasing it over three rooftops until it "
    "traded them back for half my sandwich."
)


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 199, f"entry length {len(text)} out of gate"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
    except OSError:
        target = Path(__file__).resolve().parent / "output" / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
