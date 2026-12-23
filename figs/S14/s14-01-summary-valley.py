"""S14, Chapter 1, fig:tie-page-to-keep. The curve, its two numbers, and the three ways to hold."""

from _s14_01 import MARK, PULL, PUSH, hydrogen, page, tint, well

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("s14-01-summary-valley", size=(FULL, 2.6), kind="map",
        alt="On the left the curve of energy with the words: the push wins on the steep side, the pull wins on the flat side, the depth is the price, and the "
            "place of the lowest point is the length. On the right three boxes: give, share and pool, with who does it.")
def keep(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (0, 300), (-5.6, 1), box=(0.5, 0.6, 7.6, 6.2))
    c.path([f(0, -5.6), f(300, -5.6)], color="ink", width=0.8, arrow="->")
    c.path([f(0, -5.6), f(0, 1)], color="ink", width=0.8, arrow="->")
    c.label(f(300, -5.6), "d", pos="right")
    c.label(f(0, 1), "E", pos="left")
    well(f, hydrogen, 36, 300)
    c.arrow(f(74, -4.65), f(74, 0), color=PUSH, width=1.7)
    c.text(f(80, -0.75), "depth: the price", pos="right", color=PUSH)
    c.arrow(f(0, -5.15), f(74, -5.15), color=PULL, width=1.7)
    c.text(f(82, -5.15), "bond length", pos="right", color=PULL)
    c.text(f(50, 0.55), "push wins", pos="right", color="mutedtext")
    c.text(f(158, -3.0), "pull wins", pos="right", color="mutedtext")
    for k, (word, who) in enumerate((("give", "metal, non-metal"), ("share", "non-metals"), ("pool", "metal alone"))):
        y = 5.6 - 2.05 * k
        c.rounded_rect(8.7, y - 0.8, 13.2, y + 0.75, 0.12, color=MARK, width=1.0, fill=tint(MARK, 0.9))
        c.text((10.95, y + 0.25), rf"\textbf{{{word}}}", pos="center", color=MARK)
        c.text((10.95, y - 0.35), who, pos="center")
