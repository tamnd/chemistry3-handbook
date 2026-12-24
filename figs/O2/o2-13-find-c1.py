"""O2, Chapter 13, fig:sug-find-c1. How many oxygen atoms has each corner? Three rings, the last one turned over."""

from _o2_13 import CENTRE, Chair, Flat, page, say

from chb.figlib import FULL, figure

H = 2.35


def count(c, r, k, n, dx, dy):
    say(c, r[k][0] + dx, r[k][1] + dy, rf"\textbf{{{n}}}", CENTRE if n == 2 else "mutedtext")


@figure("o2-13-find-c1", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three rings with the number of oxygen atoms beside each corner. In a flat ring of glucose the corners have 1, 1, 1, 1 and at the right end 2. In a chair of galactose it is the same. In the last ring, which is turned over, the corner with 2 is at the right end again, and CH2OH points down.")
def find(c):
    page(c, FULL, H)
    a = Flat(c, 2.3, 3.4, "glc", "a", 1.05)
    b = Chair(c, 6.85, 3.3, "gal", "b", 1.1)
    d = Flat(c, 11.2, 3.3, "glc", "a", 1.05, view="over")
    for r, places in ((a, {1: (0.42, 0.05), 2: (0.22, -0.25), 3: (-0.22, -0.25), 4: (0.32, 0.0), 5: (0.2, -0.27)}),
                      (b, {k: b.inside(k) - b[k] for k in range(1, 6)}),
                      (d, {1: (0.42, 0.0), 2: (-0.2, -0.25), 3: (-0.05, 0.27), 4: (0.32, 0.0), 5: (0.2, 0.27)})):
        for k, (dx, dy) in places.items():
            count(c, r, k, 2 if k == 1 else 1, dx, dy)
    say(c, 2.3, 0.95, "α-glucose")
    say(c, 6.85, 0.95, "β-galactose")
    say(c, 11.2, 0.95, "α-glucose, turned over")
    say(c, 6.73, 0.35, "the numbers count oxygen atoms, and only one corner has two", CENTRE)
