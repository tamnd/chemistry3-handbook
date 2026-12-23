"""S14, Chapter 7, fig:rng-ruler. Five bonds between two carbon atoms on one ruler, to scale."""

from _s14 import MARK, page
from _s14_07 import CC, RED, net, ring

from chb.figlib import FULL, figure


def lines(c, x, y, n):
    for k in range(n):
        s = 0.13 * (k - (n - 1) / 2)
        c.segment((x - 0.36, y + s), (x + 0.36, y + s), color=MARK, width=1.4)
    for s in (-1, 1):
        c.label((x + 0.58 * s, y), r"\mathrm{C}", pos="center")


@figure("s14-07-ruler-for-carbon", size=(FULL, 1.85), aspect="auto", kind="graph",
        alt="A ruler from 118 to 156 pm with five marks. The triple bond in ethyne has 120 pm, the double bond in ethene 134, benzene 139.7, graphite "
            "142 and the single bond in ethane 154. Benzene and graphite stand between the double and the single bond.")
def ruler(c):
    page(c, FULL, 1.85)

    def at(d):
        return 0.5 + 12.4 * (d - 117) / 39

    c.segment((at(117), 1.3), (at(156), 1.3), width=1.1)
    for d in range(118, 157, 2):
        c.segment((at(d), 1.3), (at(d), 1.3 - (0.22 if d % 10 == 0 else 0.12)), width=0.8)
        if d % 10 == 0:
            c.text((at(d), 0.85), str(d), size="footnotesize")
    c.text((at(136.5), 0.3), "length of the bond in pm", size="small")
    for key, words, value, n, shift in (("C2H2", "triple", "120", 3, 0), ("C2H4", "double", "134", 2, -0.35), ("C6H6", "benzene", "139.7", 0, 0),
                                        ("graphite", "graphite", "142", 0, 0.95), ("C2H6", "single", "154", 1, 0)):
        x, u = at(CC[key]), at(CC[key]) + shift
        colour = RED if n == 0 else MARK
        c.path([(x, 1.3), (x, 1.75), (u, 2.15)] if shift else [(x, 1.3), (x, 2.15)], color=colour, width=1.4)
        c.text((u, 2.4), value, color=colour, size="small")
        c.text((u, 2.85), r"\strut " + words, color=colour, size="small")
        if n:
            lines(c, u, 3.8, n)
        elif key == "C6H6":
            ring(c, (u, 3.8), 0.5, circle=True)
        else:
            net(c, (u - 0.26, 3.6), ((0, 0), (1, 0), (0, 1)), r=0.3)
