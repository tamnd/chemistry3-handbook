"""P4, Chapter 4, fig:ste-steps-cancel. Two steps, the sum, and what is crossed out."""

from _p4_04 import BACK, FORWARD, FULL, HIDDEN, page, pt, term, tint

from chb.figlib import figure

GRID = (2.2, 3.35, 4.5, 6.0, 7.5, 8.65, 9.8)


def row(c, y, words, purple=(), cross=()):
    for x, w in zip(GRID, words, strict=True):
        if w == "->":
            c.arrow((x - 0.4, y), (x + 0.4, y), width=1.0)
        elif w:
            c.label((x, y), w if w == "+" else term(w), pos="center", color=HIDDEN if w in purple else "ink")
            if w in cross:
                c.segment((x - 0.42, y - 0.2), (x + 0.42, y + 0.2), color=BACK, width=1.1)


@figure("p4-04-steps-cancel", size=(FULL, 1.7), kind="mechanism",
        alt="Step 1 in a frame: NO and O3 give NO2 and O2. Step 2 in a frame: NO2 and O give NO and O2. NO and NO2 stand on both sides and are "
            "crossed out. Under a line stands the sum without a frame: O3 and O give 2 O2.")
def cancel(c):
    page(c, FULL, 1.7)
    pt.conserved({"O3": 1, "O": 1}, {"O2": 2})
    for y, n in ((3.3, 1), (2.2, 2)):
        c.rounded_rect(0.9, y, 11.1, y + 0.85, 0.12, color=FORWARD, width=0.9, fill=tint(FORWARD, 0.95))
        c.circle((1.28, y + 0.425), 0.22, n=36, color=FORWARD, width=0.8, fill="white")
        c.text((1.28, y + 0.425), str(n), pos="center", color=FORWARD, tick=True)
    both = ("NO", "NO2")
    row(c, 3.725, ("NO", "+", "O3", "->", "NO2", "+", "O2"), both, both)
    row(c, 2.625, ("NO2", "+", "O", "->", "NO", "+", "O2"), both, both)
    c.segment((0.9, 1.75), (11.1, 1.75), width=0.9)
    row(c, 1.1, ("O3", "+", "O", "->", "2O2", "", ""))
    c.text((11.4, 3.725), "step", pos="right", gap=0, color=FORWARD)
    c.text((11.4, 2.625), "step", pos="right", gap=0, color=FORWARD)
    c.text((11.4, 1.1), "sum", pos="right", gap=0)
