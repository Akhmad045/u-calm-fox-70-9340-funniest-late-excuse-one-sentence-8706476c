#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged — make.fun entry.

Writes one funny line to /output/entry.txt: a stuck piece of toast
sets off the smoke alarm, the alarm summons the fire brigade, and
the fireman — the twist — asks for the Wi-Fi password instead of
fighting a fire. The gate allows 1-199 characters of UTF-8 text on a
single line, and the judge weighs the absurdity first, then the
tightness of the one-liner, the freshness and the wording.
"""

import os

# The line works because it escalates in three concrete beats: toast
# stuck, smoke alarm calling the fire brigade, fireman asking for the
# Wi-Fi password. Each beat is a specific, visible thing, and the last
# one reframes the emergency as a banal modern errand — the fireman
# is not there to save anyone, he just wants the password, which is
# the joke. It needs no setup outside itself, it avoids the stock
# excuses (traffic, alarm, oversleeping) entirely, and it sounds like
# a real person blurting it out at the meeting-room door. The em dash
# keeps it one sentence: no second sentence is needed for the laugh.
# The closest rivals: the GPS drive-through wedding line (one absurd
# leap, bouquet punchline, but only one beat — the toast line escalates
# twice before its twist), the goose at the zebra crossing line
# (funny image, but the "legally required to negotiate" twist is dry
# and the joke has a single beat), the lift face-recognition line
# (fresh AI angle, but the mechanism is thin — a lift sending you back
# to bed) and the autocorrect-to-retire line (clever, but the joke is
# about texting, not about why the person is late). The pick beat them
# all on the judge's first criteria: the biggest absurd leap, carried
# by named objects doing specific things to a specific person, with
# the twist landing on the last words.
ENTRY = "Sorry I'm late — my toast got stuck, the smoke alarm called the fire brigade, and the fireman asked for my Wi-Fi password."

MAX_CHARS = 199


def main():
    text = ENTRY
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in text or not text.strip():
        raise SystemExit("entry must be one non-blank line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)


if __name__ == "__main__":
    main()
