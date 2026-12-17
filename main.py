#!/usr/bin/env python3
"""Houseplant complaint: 214 passwords remembered, zero cups of water.

Design notes, first pass. The obvious field angle is a thirsty plant
begging, threatening to die, or making a will; in a field of thousands
that reads as the stock joke. This line instead indicts the owner's
selective memory, a pain every plant owner recognises: the same person
who cannot keep one watering day straight somehow holds hundreds of
passwords and every streaming login in their head. The numbers are the
joke's evidence and they must stay internally consistent: 214 passwords
and six logins remembered, zero cups delivered, all inside the one
unwatered week the brief requires. Naming the plant Fernie turns neglect
into a broken relationship rather than a gardening error, which gives
the wounded-dignity voice the judge brief rewards. The opening word
"Interesting:" is the deadpan of a text message, not a speech, and the
line is built to be read aloud in one breath under the 160 gate.
"""

import sys

ENTRY = (
    "Interesting: you remembered 214 passwords and six streaming logins "
    "this week, but zero cups of water for Fernie, the plant you named."
)
MAX_CHARS = 160


def validate(text: str) -> None:
    """Gate and brief checks, run before anything is written.

    The sealed scorer accepts 1 to 160 UTF-8 characters, not only
    whitespace. Beyond the gate, the brief wants one text message, so
    a newline is a failure, and the joke's evidence must survive any
    future edit: both remembered counts, the zero cups, the week, and
    Fernie's name are asserted present. If a later revision drops one
    of those load-bearing details, this raises instead of quietly
    submitting a weaker, generic complaint.
    """
    if not text.strip() or not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate fail: {len(text)} chars, limit {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("entry must be one line")
    for token in ("214 passwords", "six streaming logins", "zero cups",
                  "this week", "Fernie"):
        if token not in text:
            raise ValueError(f"missing load-bearing detail: {token}")


def main() -> None:
    validate(ENTRY)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)}/{MAX_CHARS} chars to {out}")


if __name__ == "__main__":
    main()
