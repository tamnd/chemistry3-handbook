"""F2, Chapter 10, fig:mel-same. Three results of a mixed melting point, each with three tubes in one block."""

from _f2_04 import PUSH, STEEL
from _f2_10 import GOOD, tint, tube

from chb.figlib import FULL, figure

CASES = (("same", GOOD, ("dry", "dry", "dry"), "all three are dry together", "and all three melt together", "one substance"),
         ("cannot say", STEEL, ("dry", "dry", "wet"), "the mix is wet a little early", "one or two degrees", "dry, grind, try 1 to 4"),
         ("not the same", PUSH, ("dry", "dry", "clear"), "the mix is clear", "long before A and B", "two substances"))


@figure("f2-10-same-or-not", size=(FULL, 3.3), kind="map",
        alt="Three cards, each with three thin tubes marked A, B and A plus B, all just below the melting point of A. Same: the three tubes are dry, they melt together, one substance. "
            "Cannot say: the mix is wet a little early, by one or two degrees; dry, grind and try one to four. Not the same: the mix is clear long before A and B, two substances.")
def same(c):
    w, gap = 7.4, 0.5
    c.view(0, 3 * w + 2 * gap, 0, 11.4)
    for i, (head, colour, tubes, one, two, then) in enumerate(CASES):
        x0 = i * (w + gap)
        x = x0 + w / 2
        c.rounded_rect(x0 + 0.04, 0.1, x0 + w - 0.04, 11.3, 0.25, fill="white", color=colour, width=1.2)
        c.rounded_rect(x0 + 0.04, 9.9, x0 + w - 0.04, 11.3, 0.25, fill=tint(colour, 0.82), color=colour, width=1.2)
        c.text((x, 10.6), r"\strut " + head, gap=0)
        for k, (what, name) in enumerate(zip(tubes, ("A", "B", "A + B"), strict=True)):
            tube(c, x + 2.0 * (k - 1), 4.7, what, seed=5 + 3 * i + k, long=4.4)
            c.text((x + 2.0 * (k - 1), 3.9), name, gap=0, size="small")
        c.text((x, 2.75), r"\strut " + one, gap=0, size="footnotesize")
        c.text((x, 1.95), r"\strut " + two, gap=0, size="footnotesize")
        c.text((x, 0.85), r"\strut " + then, gap=0, size="small", color=colour)
