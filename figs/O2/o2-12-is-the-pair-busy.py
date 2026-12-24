"""O2, Chapter 12, fig:amn-gates. Three gates for a pair, and the molecule that stops at each of them."""

from _o2_12 import PAIR, WRONG, base, cross, dots, hook, lines, mole, page, panel, words

from chb.figlib import FULL, figure

H = 2.75


@figure("o2-12-is-the-pair-busy", size=(FULL, H), aspect="auto", kind="story",
        alt="A way from left to right through three gates. The gates ask: Is there a pair? Is it beside a C=O or a ring? Is it in a double bond? Ions with four bonds stop at the first gate. "
            "Ethanamide and aniline stop at the second, with the numbers minus 0.6 and 4.6. Pyridine stops at the third with 5.2. Butan-1-amine comes through with 10.7.")
def gates(c):
    page(c, FULL, H)
    y = 4.55
    panel(c, 0.1, y - 0.75, 13.36, y + 0.75, PAIR, 0.94)
    base(c, 0.75, y - 0.05, r=0.3)
    c.path([(1.3, y), (10.35, y)], color=PAIR, width=1.6, arrow="->")
    hook(c, 10.85, y, 0.28)
    lines(c, 12.25, y, ("free: about", "8 to 11"), PAIR)
    ask = (("is there", "a pair?"), ("beside a ring", "or a C=O?"), ("in a", "double bond?"))
    for k, x in enumerate((2.4, 5.5, 8.7)):
        for s in (-0.42, 0.42):
            c.path([(x + s, y - 0.95), (x + s, y + 0.95)], color="ink", width=2.2)
        c.path([(x - 0.62, y + 0.95), (x + 0.62, y + 0.95)], color="ink", width=2.8)
        lines(c, x, y + 1.6, ask[k])
        c.path([(x, y - 0.15), (x, 3.1)], color=WRONG, width=1.2, arrow="->")
        cross(c, x + 0.27, 3.4, 0.13)
    for a, t in ((180, "R"), (90, "R"), (0, "R"), (270, "R")):
        u = {180: (-1, 0), 90: (0, 1), 0: (1, 0), 270: (0, -1)}[a]
        c.path([(2.4 + 0.2 * u[0], 1.85 + 0.2 * u[1]), (2.4 + 0.5 * u[0], 1.85 + 0.5 * u[1])], color="ink", width=1.1)
        words(c, 2.4 + 0.7 * u[0], 1.85 + 0.7 * u[1], rf"$\mathrm{{{t}}}$")
    words(c, 2.4, 1.85, r"$\mathrm{N}$")
    words(c, 2.68, 2.13, r"$+$")
    words(c, 2.4, 0.4, "no base", WRONG)
    mole(c, "acetamide", 4.75, 1.95, 0.55, color="ink")
    mole(c, "aniline", 6.6, 1.85, 0.5, color="ink")
    words(c, 4.75, 0.4, "$-$0.6", WRONG)
    words(c, 6.6, 0.4, "4.6", WRONG)
    d = mole(c, "pyridine", 8.7, 1.85, 0.6, color="ink")
    words(c, 8.7, 0.4, "5.2", WRONG)
    d = mole(c, "butan-1-amine", 11.6, 1.9, 0.6, color="ink")
    dots(c, d.atom(5), (d.atom(5)[0], 0), 0.3)
    words(c, 11.6, 0.4, "10.7", PAIR)
    c.path([(12.25, y - 0.9), (12.25, 2.75)], color=PAIR, width=1.2, arrow="->")
