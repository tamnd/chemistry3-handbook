"""P6, Chapter 1, fig:thr-problem-two-pictures. Two ways of eight atoms on sixteen places."""

from _p6_01 import ENERGY, FULL, bead, box, comb, page, rect, ways, words

from chb.figlib import figure


@figure("p6-01-problem-two-pictures", size=(FULL, 1.95), kind="drawing",
        alt="Two boxes A and B with four rows of four places each and a line in the middle. In A six dots are left "
            "of the line and two are right. In B four are left and four are right.")
def f(c):
    page(c, FULL, 1.95)
    pictures = {"A": ("##.#", "##..", ".##.", "#..."), "B": ("#..#", ".##.", "#.#.", ".#.#")}
    pictures["A"] = ("##.#", "##..", "#.#.", "#...")
    assert (ways(6, 2) * comb(8, 2), ways(4, 4) * comb(8, 4)) == (784, 4900)
    for i, (name, rows) in enumerate(pictures.items()):
        x0 = 1.5 + 6.6 * i
        a = 0.85
        left = sum(r[:2].count("#") for r in rows)
        assert sum(r.count("#") for r in rows) == 8 and left == {"A": 6, "B": 4}[name], (name, left)
        words(c, x0 - 0.45, 3.9, name)
        for r, row in enumerate(rows):
            for k, m in enumerate(row):
                x, y = x0 + a * k, 3.3 - a * r
                rect(c, x, y, x + a, y + a, color="muted", width=0.5)
                if m == "#":
                    bead(c, x + a / 2, y + a / 2, r=0.2)
        box(c, x0, 3.3 - 3 * a, x0 + 4 * a, 3.3 + a, width=1.3)
        c.segment((x0 + 2 * a, 3.3 - 3 * a - 0.15), (x0 + 2 * a, 3.3 + a + 0.15), color=ENERGY, width=1.5)
