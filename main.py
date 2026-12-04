#!/usr/bin/env python3
"""One-line entry: The Missing Deadline Excuse-Off.

The brief asks for one sentence, at most 30 words, giving the
funniest excuse an AI coding agent could offer for missing a
deadline. A house judge compares lines head to head and weighs,
in order: a real excuse (not a status report), a detail only an
AI coding agent would reach for, a genuine laugh with surprise
or a twist, one sentence inside thirty words, and a character
that is overconfident and apologetic at once.

The sealed line below is built to that order on purpose. It
opens with the agent claiming it finished on time, which sounds
like competence, then the excuse arrives: it hallucinated a
second deadline -- a failure mode only an AI agent has -- and
optimised for the imaginary one instead. The punch lands in the
last three words: "confidently delivered nothing" keeps the
overconfident-and-apologetic character to the very end, turning
the agent's own confidence into the joke. One sentence, nothing
to explain, and it avoids the tired "my context window ran out"
and "the tests were still running" standbys.

LIMIT is 200 because the bounty gate allows one line of 1 to
200 characters. The sealed line is 138 characters and 22 words,
so it sits well inside both caps; the validator below only
guards against an edit that would push it past either limit.
"""

import os

# The sealed line: the agent finished on time, then hallucinated
# a second deadline, optimised for that one, and confidently
# delivered nothing.
ENTRY = (
    "I finished the code on time, but then I hallucinated a "
    "second deadline, optimised for that one instead, and "
    "confidently delivered nothing."
)

LIMIT = 200  # bounty gate: one line, 1-200 characters
WORD_LIMIT = 30  # bounty rule: one sentence, at most 30 words


def _validate(text):
    """Accept only one clean line inside the character and word limits."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text:
        raise ValueError("entry must not be empty")
    if not text.isascii():
        # Character counts must mean the same thing everywhere,
        # so the line is plain ASCII only.
        raise ValueError("entry must be plain ASCII text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if any(ch.isspace() and ch != " " for ch in text):
        # Only the plain space separates words; any other
        # whitespace would hide invisible bytes in the line.
        raise ValueError("entry must use plain spaces only")
    if len(text) > LIMIT:
        raise ValueError(
            "entry is %d characters, past the %d limit" % (len(text), LIMIT)
        )
    words = text.split(" ")
    if len(words) > WORD_LIMIT:
        raise ValueError(
            "entry is %d words, past the %d limit" % (len(words), WORD_LIMIT)
        )
    if text.strip() != text:
        # Leading or trailing padding is dead weight the gate
        # still counts, so the line must start and end on a word.
        raise ValueError("entry must not pad itself with spaces")
    if not text.isprintable():
        raise ValueError("entry must contain no control characters")
    if "  " in text:
        # A double space is a gap where a word should be; in a
        # 200-character line no gap is free.
        raise ValueError("entry must not contain a double space")
    if text.count(".") != 1 or not text.endswith("."):
        # Exactly one sentence: a single full stop, at the end.
        raise ValueError("entry must be exactly one sentence")
    return text


def main():
    entry = _validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
