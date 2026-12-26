"""M1, Chapter 8, fig:cei-check-zip. Three repeat units: poly(alpha-methylstyrene), polypropylene, polytetrafluoroethene."""

from _m1_08 import FULL, brackets, figure, page, repeat, words


@figure("m1-08-check-zip-or-tear", size=(FULL, 1.5), kind="structure",
        alt="Three repeat units between brackets. a: a CH2 group and a carbon atom with a methyl group and a benzene ring. b: a CH2 group and a carbon atom with one methyl group and one hydrogen atom. c: two carbon atoms with two fluorine atoms each.")
def f(c):
    page(c, FULL, 1.5)
    repeat(c, "alpha-methylstyrene", 2.4, 1.25, swap=True, bond=0.62, tail=1.3)
    repeat(c, "propene", 6.8, 1.55, bond=0.75, tail=0.75)
    x, y, d = 10.4, 1.95, 0.95
    for u, v in ((x - 0.85, x - 0.2), (x + 0.2, x + d - 0.2), (x + d + 0.2, x + d + 0.85)):
        c.segment((u, y), (v, y), color="ink", width=0.8)
    for a in (x, x + d):
        c.text((a, y), "C", gap=0)
        for s in (1, -1):
            c.segment((a, y + 0.22 * s), (a, y + 0.6 * s), color="ink", width=0.8)
            c.text((a, y + 0.85 * s), "F", color="#15803D", gap=0)
    brackets(c, x - 0.5, y - 1.15, x + d + 0.5, y + 1.15)
    for a, t in ((2.4, "(a)"), (6.8, "(b)"), (10.9, "(c)")):
        words(c, a, 0.35, t)
