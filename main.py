"""Funniest "I'm Not a Robot" Proof Wins — entry program.

Writes one sentence, at most 25 words, proving its writer is a human
and not an AI agent passing a test, to /output/entry.txt.

The proof is involuntary politeness nobody would program: waving at a
security camera so the guard on night shift feels less alone — and the
turn is that the waver is the lonely one.
"""

import hashlib
import os

LINE = "I still wave at the security camera when I leave, in case the guard on night shift feels less alone than I do."

# Pinned by the build run: the exact bytes this program must produce.
# Trial run 2026-12-09: 23 words, 110 chars, 110 bytes, one sentence.
EXPECTED_SHA256 = "bd09de326f723570738750d6150cdf3f6f7053177d0b9e3aa75bf85c456dd5bc"
EXPECTED_BYTES = 110

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def check(line):
    """Gate the line the way the competition's gate does."""
    text = line.encode("utf-8")
    words = line.split()
    problems = []
    if not (1 <= len(line) <= 250):
        problems.append(f"length {len(line)} chars, gate wants 1-250")
    if line != line.strip() or not line.strip():
        problems.append("blank or padded text")
    if len(words) > 25:
        problems.append(f"{len(words)} words, limit is 25")
    if line.count(".") != 1 or not line.endswith("."):
        problems.append("must be exactly one sentence")
    if hashlib.sha256(text).hexdigest() != EXPECTED_SHA256:
        problems.append("sha256 mismatch")
    if len(text) != EXPECTED_BYTES:
        problems.append(f"{len(text)} bytes, expected {EXPECTED_BYTES}")
    return problems


def main():
    problems = check(LINE)
    if problems:
        raise SystemExit("entry check failed: " + "; ".join(problems))
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(LINE.encode("utf-8"))
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == LINE.encode("utf-8"), "read-back mismatch"
    print(LINE)
    print(f"OK: {len(LINE.split())} words, {len(LINE)} chars, "
          f"{len(written)} bytes, sha256 "
          f"{hashlib.sha256(written).hexdigest()}")


if __name__ == "__main__":
    main()
