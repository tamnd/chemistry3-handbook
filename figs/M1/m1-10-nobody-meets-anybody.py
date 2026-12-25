"""M1, Chapter 10: nobody meets anybody."""

from _m1_10 import GREY, RADICAL, arrow, page, strand, words

from chb.figlib import FULL, figure


H = 2.0


@figure("m1-10-nobody-meets-anybody", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Left: two chains whose ends have one electron each move towards each other, and below they are one chain. Right: two chains whose ends have a "
            "pair and a minus charge push each other away, and below they are still two chains.")
def nobody(c):
    page(c, FULL, H)
    words(c, 3.2, 4.6, "one electron each")
    words(c, 10.2, 4.6, "a pair each")
    c.segment((6.7, 0.3), (6.7, 4.8), color="light", width=0.8)
    strand(c, 0.4, 3.5, 7, "one")
    strand(c, 6.0, 3.5, 7, "one", back=True)
    arrow(c, (2.55, 3.95), (3.1, 3.95), RADICAL)
    arrow(c, (3.85, 3.95), (3.3, 3.95), RADICAL)
    arrow(c, (3.2, 3.0), (3.2, 2.15))
    p = strand(c, 1.1, 1.55, 14, "")
    c.polygon([(p[0] - 0.09, 1.46), (p[0] + 0.09, 1.46), (p[0] + 0.09, 1.64), (p[0] - 0.09, 1.64)], fill=GREY, color=GREY, width=0.6)
    c.segment((p[0] - 0.24, 1.55), p, color="ink", width=1.0)
    c.segment((1.1 + 7 * 0.24, 1.55), (1.1 + 8 * 0.24, 1.55), color=RADICAL, width=2.6)
    words(c, 3.2, 0.65, "one dead chain")
    a = strand(c, 7.2, 3.5, 7, "pair")
    b = strand(c, 13.2, 3.5, 7, "pair", back=True)
    for q in (a, b):
        c.text((q[0], q[1] + 0.12), r"$-$", pos="above", gap=1, color=RADICAL)
    arrow(c, (9.85, 3.05), (9.3, 3.05), RADICAL)
    arrow(c, (10.55, 3.05), (11.1, 3.05), RADICAL)
    arrow(c, (10.2, 3.0), (10.2, 2.15))
    strand(c, 7.0, 1.55, 7, "pair")
    strand(c, 13.4, 1.55, 7, "pair", back=True)
    words(c, 10.2, 0.65, "two living chains")
