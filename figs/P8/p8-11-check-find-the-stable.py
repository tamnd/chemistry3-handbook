"""P8, Chapter 11, fig:dlv-check-stable. Four curves of energy for the check question"""

from _p8_11 import A, VIOLET, Paper, page, total, words

from chb.figlib import figure


@figure("p8-11-check-find-the-stable", size=(5.3, 3.5), kind="graph",
     alt="Four small graphs with the same scale. A has no hill above zero. B has a high and broad hill of 64 kT. C has a hill of 15 kT and a shallow second hole. D has a hill of 44 kT and a second hole of 11 kT.")
def check_find_the_stable(c):
    page(c, 5.3, 3.5)
    for k, (n, i, r) in enumerate((("A", 0.3, 1e-7), ("B", 0.001, 1e-7), ("C", 0.1, 1e-7), ("D", 0.1, 3e-7))):
        x, y = 1.1 + 6.6 * (k % 2), 5.1 - 4.35 * (k // 2)
        p = Paper(c, (x, x + 5.5), (y, y + 3.4), (0, 10), (-25, 70))
        c.polygon([(x, y), (x + 5.5, y), (x + 5.5, y + 3.4), (x, y + 3.4)], fill=None, color="light", width=0.6)
        for v in (0, 50):
            c.segment(p.at(0, v), p.at(10, v), color="mutedtext" if v == 0 else "light", width=0.7)
            words(c, x - 0.12, p.at(0, v)[1], f"{v}", pos="left", size="small")
        for u in (0, 5, 10):
            words(c, p.at(u, 0)[0], y - 0.25, f"{u}", size="small")
        p.curve(lambda h, i=i, r=r: total(h, i, r), 0.1, 10, 700, color="ink", width=2.0)
        words(c, x + 5.1, y + 3.0, n, colour=VIOLET)
    words(c, 7.05, 0.18, "gap in nm; energy in $kT$", size="small", colour="mutedtext")
