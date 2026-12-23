"""S14, Chapter 10, fig:ice-lab-two-liquids. A cube of ice in water and one in cold oil, on a tray, with glasses for two people."""

from _s14 import page
from _s14_10 import OIL, RHO_0, RHO_ICE, WOOD, block, glass

from chb.figlib import FULL, figure, tint

COLOURS = "real"                                   # the yellow of cooking oil
IN_WATER, IN_OIL = 1 - RHO_ICE / RHO_0, 1 - RHO_ICE / 920
PANE = "#9FB4C0"


def goggles(c, x, y):
    for s in (-1, 1):
        c.rounded_rect(x + s * 0.42 - 0.36, y - 0.25, x + s * 0.42 + 0.36, y + 0.25, 0.14, fill=tint(PANE, 0.6), width=1.3)
    c.path([(x - 0.78, y + 0.08), (x - 1.0, y + 0.2), (x - 1.05, y + 0.02)], width=1.3)
    c.path([(x + 0.78, y + 0.08), (x + 1.0, y + 0.2), (x + 1.05, y + 0.02)], width=1.3)


@figure("s14-10-lab-ice-in-two-liquids", size=(FULL, 2.7), kind="apparatus",
        alt="A tray with two small plastic cups. In the water a cube of ice looks out by a twelfth of its height. In the yellow oil the cube lies nearly all below the surface. Both cups "
            "have the label not for eating. Two pairs of safety glasses lie beside the tray.")
def cups(c):
    page(c, FULL, 2.7)
    c.path([(0.5, 1.45), (0.65, 1.1), (9.35, 1.1), (9.5, 1.45)], width=1.6)
    c.polygon([(0.65, 1.1), (9.35, 1.1), (9.35, 1.22), (0.65, 1.22)], fill=tint(WOOD, 0.4), width=0.9)
    s = 1.25
    for x, share, fill, words in ((2.7, IN_WATER, None, "water"), (7.3, IN_OIL, tint(OIL, 0.6), "cold oil, 50 mL")):
        glass(c, x, 1.25, 1.35, 4.3, level=3.3, foot=1.15, fill=fill)
        block(c, x - 0.05, 4.55 + s * (share - 0.5), s)
        c.rounded_rect(x - 0.95, 1.6, x + 0.95, 2.5, 0.05, fill="white", width=0.7)
        c.text((x, 2.26), "not for", size="footnotesize")
        c.text((x, 1.86), "eating", size="footnotesize")
        c.text((x, 6.15), words, size="small")
        c.text((x, 0.6), "at the start", size="small")
    goggles(c, 11.7, 4.6)
    goggles(c, 11.7, 3.7)
    c.text((11.7, 2.95), "glasses,", size="small")
    c.text((11.7, 2.5), "both of you", size="small")
