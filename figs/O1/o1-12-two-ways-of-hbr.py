"""O1, Chapter 12, fig:rad-two-ways-of-hbr. One alkene and one partner, two things that come first, two products, one rule."""

from _o1_12 import BR, IN, page, put, skeletal, tint, way, words

from chb.figlib import FULL, figure

H = 2.35


@figure("o1-12-two-ways-of-hbr", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two rows that begin with propene. Upper row: a proton comes first and goes to the end carbon, which leaves a secondary cation; then "
            "bromide goes to the middle, and the product is 2-bromopropane. Lower row: a bromine atom comes first and goes to the end carbon, which "
            "leaves a secondary radical; then hydrogen goes to the middle, and the product is 1-bromopropane.")
def two_ways_of_hbr(c):
    page(c, FULL, H)
    for x, t in ((4.0, "comes first, to the end"), (7.9, "left in the middle"), (11.9, "product")):
        words(c, x, 5.55, t, "mutedtext")
    d = put(c, lambda cc, p: skeletal(cc, "propene", p, bond=0.95), 0.35, 2.75)
    x0 = d.box[2] + 0.2
    for y, first, left, then, name, t, colour in ((4.3, r"\mathrm{H^{+}}", r"\mathrm{CH_3{-}\overset{+}{C}H{-}CH_3}", r"\mathrm{Br^{-}}", "2-bromopropane", "2-bromopropane", IN),
                                                  (1.35, r"\mathrm{Br\,{\bullet}}", r"\mathrm{CH_3{-}\overset{\textstyle\bullet}{C}H{-}CH_2Br}", r"\mathrm{H\ of\ HBr}", "1-bromopropane", "1-bromopropane", BR)):
        c.path([(x0, 2.8 + (0.25 if y > 3 else -0.25)), (3.2, y)], color=colour, width=1.0, arrow="->")
        c.rounded_rect(3.35, y - 0.36, 4.65, y + 0.36, 0.12, fill=tint(colour, 0.85), color=colour, width=0.9)
        c.label((4.0, y), first, pos="center")
        way(c, 4.85, y, 0.8, colour, 1.0)
        c.label((7.35, y), left, pos="center")
        way(c, 9.1, y, 1.5, colour, 1.0)
        c.label((9.8, y + 0.3), then, pos="center")
        put(c, lambda cc, p: skeletal(cc, name, p, bond=0.8), 10.95, y + 0.1)
        words(c, 11.9, y - 0.95, t)
