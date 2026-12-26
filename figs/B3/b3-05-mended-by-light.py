"""B3, Chapter 5, fig:dmg-mended. A short form: only the electron that moves and the two bonds that open. The formulas of the first and the last state are equal."""

from _b3 import page, tint
from _b3_05 import HOT, block, number, words
from _b3_strand import FILL
from chb.figlib import FULL, figure


@figure("b3-05-mended-by-light", size=(FULL, 2.6), aspect="auto", kind="mechanism",
        alt="Three states from left to right. In the first the dye F has taken blue light and gives an electron to the block of two T. In the second the bond between the two carbons 5 is open and the block has a minus. In the third both bonds are open, two T stand apart, and the electron has gone back to the dye.")
def mended_by_light(c):
    page(c, FULL, 2.6)
    s = 0.5
    x = (2.2, 6.75, 11.3)
    states = (block(x[0], 1.55, s), block(x[1], 1.55, s, joined=("6",)), block(x[2], 1.55, s, gap=1.9, joined=()))
    if states[0].formula(("C1'", "C1'b")) != states[2].formula(("C1'", "C1'b")):
        raise ValueError("something came or left")
    for k, m in enumerate(states):
        m.said.update({"C7": "", "C7b": ""})             # a line without a word at its end is a methyl group
        hot = {("C5", "C5b"), ("C6", "C6b")} if k == 0 else {("C6", "C6b")} if k == 1 else {("C5", "C6"), ("C5b", "C6b")}
        if k == 1:
            for b in ("", "b"):
                m.bonds[frozenset(("C5" + b, "C6" + b))] = 1
        m.draw(c, hot=hot, fill=tint(FILL["T"], 0.85), hide=("C1'", "C1'b"))
        number(c, x[k] - 1.95, 6.2, k + 1)
        c.rounded_rect(x[k] - 0.55, 4.35, x[k] + 0.55, 5.05, 0.3, fill=tint("#CA8A04", 0.6 if k == 0 else 0.85), color="#CA8A04", width=1.4)
        words(c, x[k], 4.7, "F")
    c.path([(x[0] - 1.9, 5.35), (x[0] - 1.6, 5.5), (x[0] - 1.35, 5.2), (x[0] - 1.1, 5.35), (x[0] - 0.65, 4.95)], color="#2563EB", width=1.8, arrow="->", smooth=True)
    words(c, x[0] - 0.9, 5.7, "blue light", "right", "#2563EB")
    c.arrow((x[0], 4.3), (x[0], 2.35), color=HOT, width=1.5)
    words(c, x[0] + 0.12, 3.4, r"$e^-$", "right", HOT)
    words(c, x[1] + 0.12, 3.4, "one electron more", "center", HOT)
    c.arrow((x[2], 1.85), (x[2], 4.3), color=HOT, width=1.5)
    words(c, x[2] + 0.12, 3.4, r"$e^-$", "right", HOT)
    for u in (4.47, 9.02):
        c.arrow((u - 0.3, 1.8), (u + 0.3, 1.8), color="ink", width=1.2)
