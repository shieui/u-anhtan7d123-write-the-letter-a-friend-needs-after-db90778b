#!/usr/bin/env python3
"""Write a short letter to a friend after a first crypto mistake."""
import os
import sys
import tempfile
from pathlib import Path

ENTRY = """Hey,

I know that drop in your stomach. You keep checking the price, half hoping it will undo itself, half wanting to jump back in and win it back before anyone notices. I have sat exactly there, feeling foolish and a little ashamed.

The lesson I kept from mine was simple: make your mistakes small enough to survive. Before the next buy, choose an amount you could lose and still sleep, eat, and think clearly. If losing it would ruin your week, it is too much — no matter how sure it feels.

This one mistake does not make you bad at this. It makes you a beginner who has learned something real. You do not have to fix it tonight. Rest, then come back slower. I will be here."""

MAX_CHARS = 700


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    preferred = Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        probe = preferred / ".write-test"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return preferred
    except OSError:
        return Path("./output")


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("entry is blank", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry is {len(text)} chars, over {MAX_CHARS}", file=sys.stderr)
        return 1
    paragraphs = [part for part in text.split("\n\n") if part.strip()]
    if len(paragraphs) < 3:
        print("entry must keep its letter paragraphs", file=sys.stderr)
        return 1

    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"

    fd, tmp_name = tempfile.mkstemp(dir=str(directory), suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
        os.replace(tmp_name, target)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise

    written = target.read_text(encoding="utf-8")
    if written != text:
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(written)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
