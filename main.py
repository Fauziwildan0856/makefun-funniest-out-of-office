"""The Funniest Out-of-Office — make.fun entry.

Writes a single-line out-of-office auto-reply to entry.txt in the
directory named by MAKEFUN_OUTPUT_DIR (default /output/entry.txt).

Standard library only. No network access, no files outside the
output directory, no environment secrets.
"""

import os

ENTRY = (
    "I'm out until Monday. My inbox is guarded by the office dog, "
    "who has eaten three urgent emails and is now on probation with HR."
)


def resolve_output_path():
    """Return the entry.txt path from MAKEFUN_OUTPUT_DIR.

    The variable names a directory (the documented use) but a full
    file path is tolerated, and surrounding whitespace is ignored so
    a stray space in the environment cannot break the run.
    """
    raw = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if not raw:
        raw = "/output"
    if raw.endswith(".txt"):
        return raw
    return os.path.join(raw, "entry.txt")


def main():
    path = resolve_output_path()
    directory = os.path.dirname(path) or "."
    # Guard the competition gate at write time: 1-140 characters,
    # a single line, and not only whitespace.
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(ENTRY))
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
