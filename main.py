"""Late Again: The One-Line Excuse-Off entry.

Writes one repeat-offender lateness excuse to /output/entry.txt.
Candidates considered:
  1. I left on time, but I turned back because I forgot my excuse - it was still in yesterday's pants.
  2. I set three alarms, but last night I pre-snoozed all three so I would not have to wake up to do it.
  3. Same traffic as yesterday, but today it recognized me and waved me into the slow lane personally.
Candidate 1 wins: it admits the excuse was prepared in advance (repeat
offender), the forgotten-excuse turn is the surprise, and yesterday's pants
keeps it specific and sayable. Candidate 2 is the tested backup.

Revision after the first test run (97 chars, gate passed): the submitted
line adds a spoken "Sorry," so it sounds like words said while walking in,
and trims "because I forgot" to "for" so the pants punch lands faster and
the text is smaller for exact-tie breaks.
"""

import os

LINE = (
    "Sorry, I left on time but turned back for my excuse "
    "- it was still in yesterday's pants."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"length {len(text)} outside 1-140"
    assert text.strip(), "entry must not be only whitespace"
    assert text.endswith("."), "entry must be one sentence ending with a period"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    assert "\n" not in text, "entry must be a single line"
    text.encode("utf-8")

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)


if __name__ == "__main__":
    main()
