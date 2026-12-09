"""Best Excuse Wins — one-line excuse writer.

Writes a single-sentence excuse for missing a deadline to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output``).
"""

import os

ENTRY = (
    "My laptop auto-updated at 4:59pm, and the 5pm deadline now only "
    "exists as a 214-page PDF of the update's terms and conditions."
)


def _is_single_sentence(text):
    """One sentence: exactly one terminal period, at the very end."""
    stripped = text.strip()
    return (
        1 <= len(stripped.encode("utf-8")) <= 140
        and stripped.endswith(".")
        and stripped.count(".") == 1
        and stripped
    )


def main():
    if not _is_single_sentence(ENTRY):
        raise ValueError("entry must be one sentence of 1-140 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(ENTRY.encode("utf-8"))
    os.chmod(path, 0o644)
    # Round-trip check: what landed on disk must be exactly the entry.
    with open(path, "rb") as fh:
        if fh.read().decode("utf-8") != ENTRY:
            raise ValueError("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
