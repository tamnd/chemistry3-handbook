"""F4, Chapter 8, fig:chn-first-difference. Two sets of numbers, compared pair by pair."""

from _f4_chain import MARK, MINUS, page, tint

from chb.figlib import FULL, figure

LOW, HIGH = (2, 2, 4), (2, 4, 4)
FIRST = next(k for k, (a, b) in enumerate(zip(LOW, HIGH, strict=True)) if a != b)
assert FIRST == 1 and LOW < HIGH


@figure("f4-08-first-difference", size=(FULL, 1.45), aspect="auto", kind="graph",
        alt="Two rows of numbers in boxes: 2, 2, 4 from the left and 2, 4, 4 from the right. The first pair is equal. The second pair is 2 and "
            "4, in a frame, and here the upper row wins. The third pair is grey, because nobody has to look at it.")
def first_difference(c):
    page(c, FULL, 1.45)
    for row, y, name in ((LOW, 2.15, "from the left"), (HIGH, 1.05, "from the right")):
        c.text((3.3, y + 0.35), rf"\strut {name}", pos="left", gap=0, color="mutedtext")
        for k, n in enumerate(row):
            x, live = 4.0 + 2.1 * k, k == FIRST
            colour = (MARK if row is LOW else MINUS) if live else "#94A3B8"
            c.rounded_rect(x, y, x + 1.0, y + 0.7, 0.08, width=1.4 if live else 0.8, fill=tint(colour, 0.8 if live else 0.92), color=colour)
            c.text((x + 0.5, y + 0.35), rf"\strut \textbf{{{n}}}" if live else rf"\strut {n}", color=colour if live else "mutedtext")
    for k, say in enumerate(("equal: go on", "2 is lower: stop", "not looked at")):
        c.text((4.5 + 2.1 * k, 0.5), rf"\strut {say}", color=MARK if k == FIRST else "mutedtext", size="footnotesize")
    c.text((10.2, 2.5), r"\strut 2,2,4 is the lower set", pos="right", gap=0, color=MARK)
