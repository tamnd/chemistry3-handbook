"""A3, Chapter 6, fig:flm-ten-more. What ten kelvin do to the excited atoms of sodium and to those in the lower level."""

from _a3 import ANALYTE, page, tint
from _a3_06 import GLOW, share, words

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

H = 2.5
A, B = share(589.2935, 2500), share(589.2935, 2510)
MORE, LESS = 100 * (B / A - 1), 100 * (B - A) / (1 - A)
assert round(MORE, 1) == 4.0 and f"{LESS:.4f}" == "0.0007"


@figure("a3-06-ten-degrees-more", size=(WIDE, H), aspect="auto", kind="graph",
        alt="Two bars. The atoms that glow become 4 percent more. The atoms that can absorb become 0.0007 percent fewer, and this bar is only a line on the axis.")
def bars(c):
    page(c, WIDE, H)
    f = ph.Frame(c, (0, 10), (0, 5), box=(1.6, 1.25, 10.2, 5.4))
    f.axes("", "", "", "", xticks=(), yticks=range(6), yticklabels=[f"{k}" for k in range(6)], grid=True, over=(0, 0.25))
    (x0, y0), (x1, y1) = f(1.5, 0), f(3.8, MORE)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(GLOW, 0.5), color=GLOW, width=1.2)
    c.segment(f(6.2, 0), f(8.5, 0), color=ANALYTE, width=3.0)
    words(c, (x0 + x1) / 2, y1 + 0.35, "4 percent more", color=GLOW)
    words(c, f(7.35, 0)[0], y0 + 0.85, "0.0007 percent", "fewer", color=ANALYTE)
    words(c, (x0 + x1) / 2, 0.75, "atoms that glow")
    words(c, f(7.35, 0)[0], 0.75, "atoms that can absorb")
    words(c, 0.2, 5.95, "change in percent, for 10 K more", pos="right", color="mutedtext")
