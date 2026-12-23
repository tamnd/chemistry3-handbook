"""O1, Chapter 9, fig:eli-why-together. What each witness says about SN1 and E1."""

from _o1_09 import CENTRE, page, tint, words

from chb.figlib import FULL, figure

ROWS = (("the slow step", "the leaving group goes", "the leaving group goes", True),
        ("the rate grows with", "the bromide only", "the bromide only", True),
        ("the second step", "a partner joins carbon", "a base takes a proton", False),
        ("in the flask at the end", "ether or alcohol", "alkene", False))


@figure("o1-09-why-together", size=(FULL, 1.62), kind="drawing",
        alt="A table with the columns SN1 and E1. Slow step: the leaving group goes, in both. The rate grows with: the bromide only, in both. "
            "Second step: a partner joins carbon, or a base takes a proton. In the flask at the end: ether or alcohol, or alkene. "
            "The first two rows are joined as the same; the last two are different.")
def together(c):
    page(c, FULL, 1.62)
    x0, x1, x2, x3 = 0.15, 4.2, 8.7, 13.25
    top, h = 3.42, 0.82
    words(c, (x1 + x2) / 2, 3.77, "SN1", CENTRE)
    words(c, (x2 + x3) / 2, 3.77, "E1", CENTRE)
    for k, (name, a, b, same) in enumerate(ROWS):
        y = top - h * (k + 0.5)
        if same:
            c.rounded_rect(x1 + 0.1, y - 0.36, x3, y + 0.36, 0.1, fill=tint(CENTRE, 0.85), color=None)
        words(c, x0, y, name, "ink", "right")
        words(c, (x1 + x2) / 2, y, a)
        words(c, (x2 + x3) / 2, y, b)
        if same:
            c.label(((x2 + 0.02), y), "=", pos="center", color=CENTRE)
        c.segment((x0, top - h * k), (x3, top - h * k), color="light", width=0.7)
