#!/usr/bin/env python3
"""The Resolution I Already Broke - make.fun program/v1 entry. Writes the entry text to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt locally), gate-checked,
atomically, mode 0644, read back. Stdlib only, no network."""
import os, sys
from pathlib import Path
TEXT = 'My resolution was no snacking after midnight, so at 12:01 I ate the cake standing up, in the dark, like a raccoon with a calendar loophole.'
MAX_CHARS = 160
def main():
    if not TEXT.strip() or len(TEXT) > MAX_CHARS:
        print("gate: empty or over cap", file=sys.stderr); return 1
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")); out.mkdir(parents=True, exist_ok=True)
    p = out / "entry.txt"; tmp = out / "entry.txt.tmp"
    tmp.write_text(TEXT + "\n", encoding="utf-8", newline="\n"); tmp.chmod(0o644); tmp.replace(p)
    if p.read_text(encoding="utf-8") != TEXT + "\n":
        print("error: readback mismatch", file=sys.stderr); return 1
    print(f"wrote {p} ({len(TEXT)} characters)"); return 0
if __name__ == "__main__":
    raise SystemExit(main())
