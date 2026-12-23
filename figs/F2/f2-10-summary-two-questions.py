"""F2, Chapter 10, fig:mel-summary. The two questions of the chapter, the tube that answers each of them, and what the answer can miss."""

from _f2_04 import STEEL
from _f2_10 import MELT, STRANGER, tint, tube

from chb.figlib import FULL, figure

LEFT = (("narrow, and it ends", "at the known value", "as pure as we can see"), ("wide, and too early", "", "strangers, or water"))
RIGHT = (("all three melt together", "", "the same substance"), ("the mix falls far", "", "two substances"))


@figure("f2-10-summary-two-questions", size=(FULL, 3.6), kind="map",
        alt="Two columns. Is it pure? One tube, and you read its range. A narrow range at the known end means as pure as the block can see; a wide one that ends too early means strangers "
            "or water. Is it what I think? Three tubes: the solid, a known solid and their mix. All three melt together means the same substance; a mix that melts far too early "
            "means two substances. Below: a number that fits a table is no answer by itself.")
def two(c):
    c.view(0, 25, 0, 14.4)
    for x0, colour, ask, how, answers, tubes in ((0, MELT, "Is it pure?", "one tube: read the range", LEFT, (("dry", ""), ("last crystal", ""), ("clear", ""))),
                                                 (12.75, STRANGER, "Is it what I think?", "three tubes: mix with a known solid", RIGHT, (("dry", "A"), ("dry", "B"), ("clear", "A + B")))):
        w = 12.25
        c.rounded_rect(x0, 2.0, x0 + w, 14.3, 0.25, fill="white", color=colour, width=1.2)
        c.rounded_rect(x0, 12.8, x0 + w, 14.3, 0.25, fill=tint(colour, 0.82), color=colour, width=1.2)
        c.text((x0 + w / 2, 13.55), r"\strut " + ask, gap=0)
        c.text((x0 + w / 2, 12.1), r"\strut " + how, gap=0, size="small")
        for k, (what, name) in enumerate(tubes):
            x = x0 + 1.4 + 1.55 * k
            tube(c, x, 5.2, what, seed=80 + k, long=5.4)
            if name:
                c.text((x, 4.2), name, gap=0, size="footnotesize")
        if colour == MELT:
            c.segment((x0 + 0.7, 4.2), (x0 + 5.3, 4.2), color=STEEL, width=0.9, arrow="->")
            c.text((x0 + 3.0, 3.5), "warmer", gap=0, size="footnotesize", color=STEEL)
        for k, (one, more, then) in enumerate(answers):
            y = 10.6 - 3.7 * k
            c.text((x0 + 5.7, y), r"\strut " + one, pos="right", gap=0, size="footnotesize")
            if more:
                c.text((x0 + 5.7, y - 0.8), r"\strut " + more, pos="right", gap=0, size="footnotesize")
            c.text((x0 + 5.7, y - 0.85 * (2 if more else 1)), r"\strut " + then, pos="right", gap=0, size="small", color=colour)
    c.rounded_rect(0, 0.1, 25, 1.5, 0.2, fill=tint(STEEL, 0.88), color=STEEL, width=1.0)
    c.text((12.5, 0.8), r"\strut a number that fits a table is no answer by itself", gap=0, size="small")
