"""E1, Chapter 10, fig:glu-why-not-below-five-degrees. Two binders and the temperature at which each of them makes a film."""

from _e1_10 import CHAIN, box, page, tint, words

from chb.figlib import FULL, figure

LO, HI = 0, 30
ROWS = [("a soft binder", 5), ("a harder binder", 18), ("the harder one with a helper", 8)]     # the limits of the last two are invented


@figure("e1-10-why-not-below-five-degrees", size=(FULL, 2.6), kind="graph",
        alt="Three bars over a scale of temperature from 0 to 30 degrees Celsius. In each bar the left part is white with round grey balls and gaps, and the right part is a filled "
            "film. The border stands at 5 degrees for a soft binder, at 18 degrees for a harder one, and at 8 degrees for the harder one with a helper.")
def limits(c):
    page(c, FULL, 2.6)
    x0, x1 = 4.6, 13.2

    def at(v):
        return x0 + (x1 - x0) * (v - LO) / (HI - LO)
    for k, (name, limit) in enumerate(ROWS):
        y = 4.55 - 1.3 * k
        words(c, x0 - 0.25, y + 0.42, [name] if k < 2 else ["the harder one", "with a helper"], pos="left")
        box(c, x0, y, at(limit), y + 0.84, fill="white", color=None)
        box(c, at(limit), y, x1, y + 0.84, fill=tint(CHAIN, 0.6), color=None)
        n = int((at(limit) - x0 - 0.06) / 0.34)
        for i in range(n):
            for j in range(2):
                c.circle((x0 + 0.2 + 0.34 * i, y + 0.2 + 0.4 * j), 0.15, color="#52525B", width=0.7, fill="#E4E4E7")
        box(c, x0, y, x1, y + 0.84, width=0.9)
        c.segment((at(limit), y - 0.1), (at(limit), y + 0.94), color="ink", width=1.8)
        words(c, at(limit) + 0.15, y + 0.42, f"a film from {limit} °C on", pos="right")
    c.segment((x0, 1.5), (x1, 1.5), color="ink", width=0.8)
    for v in range(0, 31, 5):
        c.segment((at(v), 1.5), (at(v), 1.4), color="ink", width=0.8)
        words(c, at(v), 1.12, str(v))
    words(c, (x0 + x1) / 2, 0.55, "temperature of the wall in °C")
    c.circle((0.45, 1.3), 0.15, color="#52525B", width=0.7, fill="#E4E4E7")
    words(c, 0.75, 1.3, "hard balls and gaps", pos="right")
    box(c, 0.28, 0.4, 0.62, 0.7, fill=tint(CHAIN, 0.6), color=CHAIN)
    words(c, 0.75, 0.55, "one film", pos="right")
