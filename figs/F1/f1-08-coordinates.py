"""F1, Chapter 8, fig:vec-coordinates. The three atoms of water on squared paper, with the coordinates of each."""

from _f1_08 import FIRST, H1, H2, O, SECOND, atom

from chb.figlib import WIDE, figure

K = 4.0                                                    # centimetres on the page for one angstrom


@figure("f1-08-coordinates", size=(WIDE, 2.5), kind="drawing",
        alt="Squared paper with an x axis and a y axis. The oxygen of water sits a little above the zero, at 0 and 0.1173. The two "
            "hydrogens sit below it, at minus 0.7572 and minus 0.4692, and at plus 0.7572 and minus 0.4692 angstrom.")
def coordinates(c):
    c.fixed = 1.0
    c.grid(-4.8, 4.8, -2.4, 1.6, step=0.8, color="light")
    c.arrow((-5.0, 0), (5.3, 0), color="muted", width=0.9)
    c.arrow((0, -2.6), (0, 2.0), color="muted", width=0.9)
    c.label((5.4, 0), "x", pos="right", gap=0)
    c.label((0, 2.1), "y", pos="above", gap=0)
    for x in (-1, -0.6, 0.6, 1):
        c.text((K * x, 0), f"{x:g}".replace("-", "−"), pos="above", gap=2, size="footnotesize", color="muted")
    o, h1, h2 = ((K * p[0], K * p[1]) for p in (O, H1, H2))
    for h in (h1, h2):
        c.segment(o, h, width=2.6, color="muted")
    atom(c, o, "O", 0.34)
    for h in (h1, h2):
        atom(c, h, "H", 0.27)
    c.point((0, 0), r=1.6, color=SECOND)
    c.text((0.45, 1.15), "(0, 0.1173)", pos="right", gap=0, color=FIRST)
    c.text((h1[0] - 0.1, h1[1] - 0.35), "(−0.7572, −0.4692)", pos="below", gap=0, color=FIRST)
    c.text((h2[0] + 0.1, h2[1] - 0.35), "(0.7572, −0.4692)", pos="below", gap=0, color=FIRST)
