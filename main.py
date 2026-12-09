"""Wi-Fi Password Punchline Sprint entry.

Writes one original one-line joke about Wi-Fi passwords to
/output/entry.txt. Deterministic: no clock, no randomness, no network,
no model calls. The line is 91 characters, one line, inside the 1-140
gate.
"""

from pathlib import Path

SETUP = "I changed the Wi-Fi password to something unguessable"
TURN = "it worked:"
PUNCH = "now even I can't get in."
EM_DASH = "\u2014"


def build_joke() -> str:
    """Assemble the single joke line from its parts.

    Setup: a password made unguessable on purpose. Turn: the plan
    worked. Snap: the person locked out is the one who set it.
    """
    return f"{SETUP} {EM_DASH} {TURN} {PUNCH}"


def main() -> None:
    """Write the joke line to /output/entry.txt, exactly, no newline."""
    joke = build_joke()
    assert 1 <= len(joke) <= 140, f"joke is {len(joke)} chars, gate is 1-140"
    assert joke.strip(), "joke must not be only whitespace"
    assert "\n" not in joke, "joke must be a single line"
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
    except OSError:
        target = Path(__file__).resolve().parent / "output" / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(joke, encoding="utf-8")
    print(f"Wrote {len(joke)} characters to {target}")


if __name__ == "__main__":
    main()
