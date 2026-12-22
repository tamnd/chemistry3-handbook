"""F4, Chapter 6, fig:dep-front-back. The parts of the circle: what belongs to the front carbon and what to the back one."""

from _f4_06 import page, spokes

from chb.figlib import FULL, figure


@figure("f4-06-front-and-back", size=(FULL, 1.46), aspect="auto", kind="drawing",
        alt="Three drawings. The front carbon is a dot where three lines meet. The back carbon is a circle with three lines that "
            "begin at its rim. Put together they are the drawing of Newman, with the front lines over the circle.")
def front_and_back(c):
    page(c, FULL, 1.46, low=0.65)
    y, r = 2.85, 0.55
    names = ("CH3", "H", "H")
    for x, parts, words in ((2.2, "f", "the front carbon"), (6.7, "b", "the back carbon"), (11.2, "fb", "both")):
        if "b" in parts:
            c.circle((x, y), r, color="accent", width=1.2)
            spokes(c, (x, y), names, 60, 1.15, inner=r, color="accent", line=1.2)
        if "f" in parts:
            spokes(c, (x, y), names, 0, 1.15)
            c.circle((x, y), 0.06, n=16, fill="ink")
        c.text((x, 1.0), words, color="accent" if parts == "b" else "ink")
    c.text((4.45, y), "+")
    c.text((8.95, y), "=")
