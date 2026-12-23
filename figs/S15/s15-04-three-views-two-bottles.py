"""S15, Chapter 4, fig:kar-three-views-two-bottles. Two equal bottles in the three views."""

from _s15 import pocket_scale
from _s15_04 import RHO, bottle

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

assert round(1.784 / 0.0813, 1) == 21.9 and abs(RHO["CO2"] - 1.784) < 0.0005


@figure("s15-04-three-views-two-bottles", size=(FULL, 2.5), panels=3, kind="three-views",
        alt="Two bottles in three views. What you see: two bottles of one litre that look alike, one with hydrogen and 0.0813 g, one with carbon dioxide and 1.784 g. What the particles do: five molecules H2 in one box and five molecules CO2 in the other, far apart, moving. "
            "What the symbols say: d equals 21.9, and M equals 2.016 g/mol times d, or 44.2 g/mol.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.0)
    for x, t, g in ((2.6, "0.0813 g", r"\mathrm{H_2}"), (7.4, "1.784 g", r"\mathrm{CO_2}")):
        top = pocket_scale(see, x, 2.7, "", w=3.6)
        bottle(see, x, top, 2.5, 4.4)
        see.label((x, 1.9), g, pos="center")
        see.text((x, 0.95), t, pos="center")
    for y, g, s in ((5.1, "H2", 3), (1.8, "CO2", 5)):
        ch.fill(do, ch.box(do, 1.2, y, 8.8, y + 2.9), {g: 5}, r=0.42, seed=s)
    do.text((5.0, 1.0), "equal numbers", pos="center")
    symbols.label((5.0, 6.4), r"d = \frac{1.784}{0.0813} = 21.9", pos="center")
    symbols.label((5.0, 4.0), r"M = 2.016\,\tfrac{\mathrm{g}}{\mathrm{mol}} \times d", pos="center")
    symbols.label((5.0, 2.3), r"= 44.2\,\tfrac{\mathrm{g}}{\mathrm{mol}}", pos="center")
