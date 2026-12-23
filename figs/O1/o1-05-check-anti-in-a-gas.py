"""O1, Chapter 5, fig:trn-check-gas. Two bars with the shares of butane, one for each of two energies."""

from _o1_05 import CENTRE, DEAR, GAUCHE, SHAPE, page, shares, tint, words

from chb.figlib import WIDE, figure

HIGH = 1.25
ROWS = (("A", shares((0, SHAPE["butane gauche in the gas"], SHAPE["butane gauche in the gas"]))), ("B", shares((0, GAUCHE, GAUCHE))))
assert [round(100 * float(s[0]), 1) for _, s in ROWS] == [60.7, 69.8]


@figure("o1-05-check-anti-in-a-gas", size=(WIDE, HIGH), aspect="auto", kind="drawing",
        alt="Two bars of the same length, each with a part for the anti form and two equal parts for the gauche forms. In bar A the "
            "anti part is 61 percent. In bar B it is 70 percent.")
def check_gas(c):
    page(c, WIDE, HIGH)
    for (name, share), y in zip(ROWS, (1.9, 0.6), strict=True):
        words(c, 0.5, y + 0.35, rf"\textbf{{{name}}}")
        x = 1.0
        for s, ink, word in zip(share, (CENTRE, DEAR, DEAR), ("anti", "gauche", "gauche"), strict=True):
            wide = 9.3 * float(s)
            c.polygon([(x, y), (x + wide, y), (x + wide, y + 0.75), (x, y + 0.75)], fill=tint(ink, 0.75), color=ink, width=0.9)
            words(c, x + wide / 2, y + 0.36, word, color=ink)
            x += wide
