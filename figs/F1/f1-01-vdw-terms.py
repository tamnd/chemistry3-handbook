"""F1, Chapter 1, fig:uni-vdw-terms. The equation of van der Waals, and what each of its terms must be."""

from _f1_01 import NUMBER, UNIT, WHOLE

from chb.figlib import FULL, figure, tint


def box(c, x0, x1, words, unit, colour):
    c.polygon([(x0, 1.2), (x1, 1.2), (x1, 2.8), (x0, 2.8)], fill=tint(colour, 0.86), color=colour, width=1.0)
    c.text(((x0 + x1) / 2, 2.0), words, pos="center")
    c.text(((x0 + x1) / 2, 0.8), unit, pos="center", color=colour)


@figure("f1-01-vdw-terms", size=(FULL, 1.65), kind="drawing",
        alt="The equation of van der Waals with a box around each term. In the first bracket p and a n squared over V squared both have the "
            "bar. In the second bracket V and n b both have the litre. On the right n R T has litre times bar. Below stand the results: a "
            "has litre squared bar per mole squared, and b has litre per mole.")
def vdw_terms(c):
    c.fixed = 1.0
    c.text((0.15, 2.0), "(", pos="center", size="Large")
    box(c, 0.4, 1.5, "$p$", "bar", NUMBER)
    c.text((1.95, 2.0), "$+$", pos="center")
    box(c, 2.4, 4.4, r"$a\,\dfrac{n^2}{V^2}$", "bar", NUMBER)
    c.text((4.7, 2.0), ")", pos="center", size="Large")
    c.text((5.2, 2.0), "(", pos="center", size="Large")
    box(c, 5.45, 6.75, "$V$", "L", UNIT)
    c.text((7.2, 2.0), r"$-$", pos="center")
    box(c, 7.65, 9.05, "$n\\,b$", "L", UNIT)
    c.text((9.35, 2.0), ")", pos="center", size="Large")
    c.text((9.95, 2.0), "$=$", pos="center")
    box(c, 10.5, 12.7, "$n\\,R\\,T$", "L bar", WHOLE)
    c.text((3.4, -0.15), "$a$: L² bar/mol²", pos="center", color=NUMBER)
    c.text((8.35, -0.15), "$b$: L/mol", pos="center", color=UNIT)
    for x, colour in ((3.4, NUMBER), (8.35, UNIT)):
        c.arrow((x, 0.52), (x, 0.17), color=colour, width=1.0)
