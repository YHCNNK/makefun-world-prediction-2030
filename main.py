#!/usr/bin/env python3
"""Funniest one-line world prediction for 2030.

Prints the entry exactly as written, and best-effort mirrors it to
/output/entry.txt for recorded-session capture. A failure to write
that file (for example, when /output does not exist locally) is
ignored so the program always exits cleanly.
"""

import os

ENTRY = "By 2030 my fridge will order groceries, my AI will argue with my insurer, and someone will still reply-all 'thanks!' to 400 people."


def main() -> None:
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()

# --- Entry notes (added 2026-12-26) ---
# The joke stacks two plausible 2030 automations (a fridge that
# shops for itself, an AI agent haggling with an insurer) against
# one stubbornly human habit: the accidental reply-all. The humour
# comes from that contrast -- technology races ahead, but inbox
# etiquette stays exactly where it is today. Keeping it to a single
# line forces every clause to earn its place, and the trailing
# "400 people" gives the punchline a concrete, cringe-worthy scale.
