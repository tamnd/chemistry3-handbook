"""M1, Chapter 14: the circle of oxidation in a plastic."""

from _m1_14 import LOOSE, RADICAL, TWO, WRONG, box, link, page, words

from chb.figlib import FULL, figure

H = 3.0


@figure("m1-14-sun-oxygen-chain", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A circle with three stations. P with one electron takes up oxygen and becomes POO with one electron. This takes a hydrogen "
             "atom from a chain PH, leaves POOH, and makes a new P with one electron. Light starts the circle at P. From POOH an arrow leads "
             "down to PO with one electron, and from there to a cut chain.")
def circle(c):
    page(c, FULL, H)
    a = box(c, 4.0, 6.6, 2.1, 0.85, "$\\mathrm{P}\\bullet$", RADICAL, True)
    b = box(c, 9.4, 6.6, 2.1, 0.85, "$\\mathrm{POO}\\bullet$", RADICAL, True)
    p = box(c, 9.4, 3.6, 2.1, 0.85, "$\\mathrm{POOH}$", TWO)
    r = box(c, 9.4, 1.1, 2.1, 0.85, "$\\mathrm{PO}\\bullet$", RADICAL, True)
    link(c, a, b)
    words(c, 6.7, 7.0, "takes up $\\mathrm{O_2}$")
    link(c, b, p)
    words(c, 9.65, 5.1, "takes H from a chain PH", "ink", "right")
    c.path([(8.9 - 4.4 * t, 6.1 - 2.8 * t * (1 - t)) for t in (0.05 * k for k in range(21))], color="ink", width=0.9, arrow="->")
    words(c, 6.7, 4.95, "and this chain is the new $\\mathrm{P}\\bullet$")
    s = box(c, 1.2, 6.6, 1.9, 0.85, ("light",), LOOSE)
    link(c, s, a, dash="dashed")
    words(c, 0.25, 5.75, "only for the start", "mutedtext", "right")
    link(c, p, r)
    words(c, 9.65, 2.35, "light or heat, later", "ink", "right")
    k = box(c, 3.5, 1.1, 3.4, 0.95, ("a cut chain,", "and new radicals"), WRONG)
    link(c, r, k)
    words(c, 6.8, 1.45, "a C$-$C bond opens")
    words(c, 0.25, 3.6, "P: a chain", "mutedtext", "right")
    words(c, 0.25, 3.1, "$\\bullet$: a single electron", "mutedtext", "right")
