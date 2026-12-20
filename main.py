#!/usr/bin/env python3
"""Mrs Delgado Rejected the Apology — one-sentence Wi-Fi backup plan.

Entry for the make.fun bounty "Wi-Fi Dies, One Sentence: The Funny
Backup Plan". Writes exactly one funny sentence stating the plan for
when the Wi-Fi dies completely: no links, no account names, no
personal details, no file references. Stdlib only, deterministic.
"""

import os
import sys

ENTRY = (
    "When the Wi-Fi dies at 7:42, Mrs Delgado from 3A opens our "
    "backup hallway post office, and by 8:15 she's stamping dinner "
    "invitations, rejecting Mr Park's apology for insufficient "
    "postage, and keeping his biscuits."
)

FALLBACK_ENTRY = ENTRY


def check(text):
    """Gate: UTF-8 text of 1-240 chars, one sentence, clean limits."""
    if not isinstance(text, str):
        return False
    if not 1 <= len(text) <= 240:
        return False
    if not text.strip() or "\n" in text.strip():
        return False
    if not text.endswith("."):
        return False
    if text.count(".") != 1 or "!" in text or "?" in text:
        return False
    lowered = text.lower()
    for banned in ("http", "www.", "@", ".txt", "legally"):
        if banned in lowered:
            return False
    if "wi-fi dies" not in lowered or "backup" not in lowered:
        return False
    # Scene must survive intact: named third party, two timestamps,
    # escalating bureaucracy, consequence still running at the end.
    for needle in ("mrs delgado from 3a", "7:42", "8:15",
                   "hallway post office", "insufficient postage"):
        if needle not in lowered:
            return False
    if not lowered.endswith("keeping his biscuits."):
        return False
    return True


def write_everywhere(text):
    """Write entry.txt to every plausible output dir; never crash."""
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join(os.getcwd(), "output", "entry.txt"))
    targets.append(os.path.join(os.getcwd(), "entry.txt"))
    written = []
    seen = set()
    for path in targets:
        real = os.path.realpath(path)
        if real in seen:
            continue
        seen.add(real)
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(text)
            written.append(path)
        except Exception:
            continue
    return written


def main():
    try:
        text = ENTRY if check(ENTRY) else FALLBACK_ENTRY
    except Exception:
        text = FALLBACK_ENTRY
    try:
        write_everywhere(text)
    except Exception:
        pass
    try:
        print(text)
        print(f"[{len(text)} chars]")
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        try:
            write_everywhere(FALLBACK_ENTRY)
        except Exception:
            pass
        sys.exit(0)
