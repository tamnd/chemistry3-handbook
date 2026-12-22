"""S13, Chapter 6, fig:tea-sodium-prices-to-scale. The opening again, with its words: the eleven prices of sodium."""

from _s13 import page
from _s13_06 import PRICES, bars, eV

from chb.figlib import FULL, figure

NA = PRICES["Na"]
WORDS = [eV(v) if v < 1000 else f"{v:.0f}" for v in NA]
assert WORDS == ["5.14", "47.3", "71.6", "98.9", "138", "172", "209", "264", "300", "1465", "1649"]


@figure("s13-06-sodium-prices-to-scale", size=(FULL, 3.1), kind="graph",
        alt="The eleven prices of sodium as bars on an even scale, in electronvolts: 5.14, then 47.3, 71.6, 98.9, 138, 172, 209, "
            "264 and 300, and at the end 1465 and 1649. The first bar is only a line on the ground.")
def scale(c):
    page(c, FULL, 3.1)
    box = (1.2, 1.35, 13.0, 7.0)
    at = bars(c, box, NA, 1700, numbers=WORDS)
    for k, (x, _) in enumerate(at):
        c.label((x, box[1]), str(k + 1), pos="below", size="footnotesize", gap=3, tick=True)
    for v in (0, 500, 1000, 1500):
        y = box[1] + (box[3] - box[1]) * v / 1700
        c.segment((box[0], y), (box[0] - 0.1, y), color="ink", width=0.7)
        c.label((box[0] - 0.1, y), str(v), pos="left", size="footnotesize", gap=2, tick=True)
    c.arrow((box[0], box[1]), (box[0], 7.3), color="ink", width=0.7)
    c.text((box[0] + 0.1, 7.3), "Price (eV)", pos="right")
    c.text((7.1, 0.35), "Number of the electron, in the order in which they are taken")
