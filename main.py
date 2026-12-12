"""Entry writer for the make.fun bounty 'Your Dog's One-Line Yelp
Review of Living With You'.

Round-7 challenger (12 Dec 2026): the standing v6 line (the feigned
limp, healed Wednesday) ranked 438/4229 in round 6, up from v5's
980/3906 and v4's 1121/3523, but only the top 5 places pay. Its
weakest leg was dog voice: a five-day feigned limp is scheming in a
human-adjacent way, and its best beat sat in the fourth clause. This
challenger fixes both: the joke lands in the first clause (the owner
singing ABBA to the shower head in the rain box), the reasoning is
pure animal throughout (guarding the door in case he drowns, coming
out smelling wrong), and the reviewer's verdict closes it. No food,
no deception, no feigned injury. It beat v6 on a dev set scored per
the kit criteria (46 vs 44 of 50) and on held-out pairwise legs
under reversed criteria against both v6 and v4; see the gate record
alongside this entry. Its weakest leg is familiarity: a singing
shower and a waiting dog are known shapes, carried here by the
rain-box framing and the smelling-wrong beat.
"""

import os
from pathlib import Path

# The graded line: one line, 165 characters. Rating first, then the
# rain-box joke in clause one, the drowning guard duty, the
# smelling-wrong beat, and the reviewer's closing verdict.
# Concatenation must stay byte-identical to the line that passed the
# swap gate.
ENTRY = (
    "5 stars: he stands in the rain box singing ABBA to the shower "
    "head every morning, I guard the door in case he drowns, he "
    "comes out smelling wrong, would rescue again"
)

MAX_ENTRY_CHARS = 199


def check_gate(text):
    """Mirror the bounty gate: one line, 1-199 chars, UTF-8 text.

    Beyond the kit's basic shape checks, this guards the exact
    properties the graded line won on: the Yelp rating opens it, the
    rain-box joke lands in the first clause, the ABBA-to-the-shower-
    head habit pins it to one household, and the closing verdict
    lands last with no explanatory tail after it.
    """
    assert text.strip(), "entry is only whitespace"
    assert text == text.strip(), "entry must have no leading/trailing whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert "  " not in text, "entry must not contain double spaces"
    assert "\u2014" not in text, "entry must not contain an em-dash"
    assert 1 <= len(text) <= MAX_ENTRY_CHARS, (
        f"entry is {len(text)} chars, outside 1-199"
    )
    assert text.startswith("5 stars: "), "entry must open with its Yelp rating"
    assert "rain box singing ABBA to the shower head" in text, (
        "entry must keep its first-clause joke and household pin"
    )
    assert "in case he drowns" in text, "entry must keep its guard-duty beat"
    assert "smelling wrong" in text, "entry must keep its dog-logic beat"
    assert text.endswith("would rescue again"), "entry must close on its verdict"


def main():
    check_gate(ENTRY)
    output_path = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # Pin UTF-8 and a bare LF so the file is byte-stable on any
    # platform, then verify at the byte level rather than trusting
    # the write call: a truncated, re-encoded or double-newlined
    # output must fail here, not at grading.
    payload = ENTRY + "\n"
    output_path.write_text(payload, encoding="utf-8", newline="\n")
    written_bytes = output_path.read_bytes()
    assert written_bytes == payload.encode("utf-8"), (
        "written bytes do not match ENTRY"
    )
    written = written_bytes.decode("utf-8")
    assert written.count("\n") == 1 and written.endswith("\n"), (
        "output must be a single line ending in one newline"
    )
    assert b"\r" not in written_bytes, "output must not contain CR bytes"
    check_gate(written.rstrip("\n"))


if __name__ == "__main__":
    main()
