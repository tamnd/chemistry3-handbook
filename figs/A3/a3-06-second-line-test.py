"""A3, Chapter 6, fig:flm-second. Two waters, each read at two lines of zinc."""

from _a3 import ANALYTE, DISTURB, hatch, model, page, tint
from _a3_06 import words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.4
WATERS = (("water P", 0.52, 0.50), ("water Q", 0.19, 0.11))        # mg/L at 213.856 nm and at 206.200 nm, invented


@figure("a3-06-second-line-test", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two pairs of bars for the amount of zinc in milligrams in a litre. Water P gives 0.52 at 213.856 nanometres and 0.50 at 206.200 nanometres. "
            "Water Q gives 0.19 and 0.11, and the part of the first bar that is higher than the second is hatched.")
def pairs(c):
    page(c, FULL, H)
    for k, (name, one, two) in enumerate(WATERS):
        x = 1.2 + 6.4 * k
        f = ph.Frame(c, (0, 4), (0, 0.6), box=(x, 1.1, x + 5.4, 5.1))
        f.axes("", "", "", "", xticks=(), yticks=(0, 0.2, 0.4, 0.6), grid=True, over=(0.1, 0.1))
        for at, v, nm in ((1.1, one, "213.856 nm"), (2.9, two, "206.200 nm")):
            (x0, y0), (x1, y1) = f(at - 0.5, 0), f(at + 0.5, min(one, two) if one - two > 0.05 else v)
            c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(ANALYTE, 0.55), color=ANALYTE, width=1.0)
            if v - min(one, two) > 0.05:
                hatch(c, x0, y1, x1, f(0, v)[1], DISTURB, 0.2)
            words(c, (x0 + x1) / 2, f(0, v)[1] + 0.27, f"{v:.2f}")
            words(c, (x0 + x1) / 2, 0.72, nm, color="mutedtext")
        words(c, x + 2.7, 5.65, name + (": the two agree" if one - two < 0.05 else ": they do not"))
    words(c, 0.2, 0.25, "zinc in mg/L, read at two lines", pos="right", color="mutedtext")
    model(c, 13.3, 0.25)
