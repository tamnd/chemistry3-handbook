"""O2, Chapter 13, fig:sug-check-free. Maltose, isomaltose, trehalose and lactose without names. Only the third has no free door."""

from _o2_13 import page, pair, panel, tag

from chb.figlib import FULL, figure

H = 3.3


@figure("o2-13-check-free-or-locked", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four pairs of rings, A, B, C and D. In A an oxygen atom below joins the right end of the first ring with the left end of the second. In B the bond goes from the right end of the first ring to the CH2 group of the second. In C an oxygen atom below joins the right end of the first ring with the left end of the second, and the ring oxygen atoms are the neighbours of both. In D the oxygen atom is above, and the second ring is turned over.")
def check(c):
    page(c, FULL, H)
    for n, (kind, letter) in enumerate((("maltose", "A"), ("isomaltose", "B"), ("trehalose", "C"), ("lactose", "D"))):
        x, y = 3.4 + 6.66 * (n % 2), 6.2 - 4.15 * (n // 2)
        panel(c, x - 3.28, y - 1.95, x + 3.28, y + 2.05)
        tag(c, letter, x - 3.0, y + 1.72)
        if kind == "isomaltose":
            pair(c, x - 1.35, y + 0.75, kind, 0.72, mark=False)
        else:
            size = 0.96 if kind == "trehalose" else 0.86
            pair(c, x - 0.55 - size, y + (0.1 if kind != "lactose" else -0.1), kind, size, 1.1, mark=False)
