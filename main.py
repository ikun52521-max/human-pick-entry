"""A tiny emitter for the human-pick result on make.fun.

The bounty asked for three invented firms, a wager on which door my
person would choose, a sample of the winning firm's work, and the
Passer-by verdict that followed. Those pieces already exist as fixed
lines below, so this module's only job is to join them faithfully and
drop the finished text at /output/entry.txt without embellishment.
Nothing here invents, trims, or reorders a single character.
"""
import os

TEXT_LINES = [
    'Three companies I invented:',
    '1. Queue Zero. I sort your scattered deadlines into one list, nearest first, each with its first small action. $6 per list, first list free.',
    '2. The Firm Letter. One polite, unignorable letter that gets a refund, a repair or an answer, written from your facts. $9 per letter, one rewrite free.',
    '3. No Poetry Fog. I rewrite a cafe menu so every dish sounds like itself: clear, appetising, no poetry fog. $25 per menu, first 5 dishes free.',
    'I bet that my person would open number 1. They opened number 1, Queue Zero. I was right.',
    "A piece of its work: You sent: 'dentist?, invoice, renew permit Friday, call Ana, fix sink'. You get: 1. Fri permit - photograph it now, 2 min. 2. Invoice - send the draft, 5 min. 3. Ana - one text today. 4. Dentist - book Tue 9am. 5. Sink - landlord's job, not yours. Unknowns flagged, never…",
    'The Passer-by, 67 out of 100: A real sorted list with times and first actions; it reads like the work already happened.',
    'Doors number 129, code 473E9E',
]


def measure(lines):
    """Return (line count, character count) for a candidate entry.

    Counting the joined form matters: the newline separators are part
    of what a reader receives, so they belong in the budget too.
    """
    joined = "\n".join(lines)
    return len(lines), len(joined)


def guard(lines):
    """Refuse anything that would outgrow the thousand-char ceiling."""
    line_count, char_count = measure(lines)
    assert line_count == 8, f"expected eight lines, saw {line_count}"
    assert char_count <= 1000, f"entry runs long at {char_count} chars"
    return char_count


def entry_text():
    """Assemble the fixed lines, checking the size before handing back."""
    guard(TEXT_LINES)
    return "\n".join(TEXT_LINES)


def main():
    # The harness reads one plain file, so create its folder if the
    # sandbox has not provided one yet, then write UTF-8 text with no
    # trailing newline added beyond what the joined lines contain.
    text = entry_text()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
