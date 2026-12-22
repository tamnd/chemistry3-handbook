"""F3, Chapter 4, fig:tru-known-addition. What comes back of an amount that was added on purpose."""

from _f3_04 import MEAN, READ, tint

from chb.figlib import WIDE, figure

BEFORE, ADDED, AFTER = 2.7, 5.0, 7.2
BACK = AFTER - BEFORE
assert abs(BACK - 4.5) < 1e-9 and abs(BACK / ADDED - 0.90) < 1e-9 and abs(BEFORE / 0.90 - 3.0) < 1e-9


@figure("f3-04-known-addition", size=(WIDE, 2.0), kind="drawing",
        alt="Three level bars to one scale. First the extract with 2.7 milligrams in a litre. Then what should be found after "
            "adding 5.0, which is 7.7. Then what is found, 7.2: the same 2.7 and only 4.5 of the 5.0. A dashed piece of "
            "0.5 is missing.")
def known_addition(c):
    x0 = 2.6

    def piece(x, w, y, words, colour, k):
        c.polygon([(x, y), (x + w, y), (x + w, y + 0.6), (x, y + 0.6)], fill=tint(colour, k), color=colour, width=0.8)
        c.text((x + w / 2, y + 0.3), words, pos="center")

    for y, head in ((2.3, "extract"), (1.3, "expected"), (0.3, "found")):
        c.text((0, y + 0.3), head, pos="right", gap=0)
        piece(x0, BEFORE, y, "2.7", READ, 0.55)
    piece(x0 + BEFORE, ADDED, 1.3, "5.0 added", "muted", 0.8)
    piece(x0 + BEFORE, BACK, 0.3, "4.5 come back", "muted", 0.8)
    x = x0 + BEFORE + BACK
    c.polygon([(x, 0.3), (x + 0.5, 0.3), (x + 0.5, 0.9), (x, 0.9)], color=MEAN, width=1.0, dash="dashed")
    for y, t in ((2.3, None), (1.3, "7.7"), (0.3, "7.2")):
        if t:
            c.text((x0 + 7.95, y + 0.3), t, pos="right", gap=0)
    c.text((x + 0.25, 0.22), "0.5 missing", pos="below", gap=1, color=MEAN)
    c.text((x0 + BEFORE + 0.3, 2.6), "iron, mg/L", pos="right", gap=0, color="muted")
