"""P7, Chapter 12, fig:pou-lab-four-clips. The row of the home lab: four open glasses, one home zero."""

from _p7 import COPPER, METAL, STRUT, ZINC, liquid, page, plate, vessel
from _p7_02 import dial

from chb.figlib import FULL, MARK, figure

COLOURS = "real"
RED = "#BE123C"


@figure("p7-12-lab-four-clips", size=(FULL, 3.1), kind="apparatus",
        alt="Four open glasses A to D on a tray with labels: water, salt, soda, salt and zinc. In each a bent paper clip hangs over the right rim. In D a peg above the water holds a zinc strip "
            "and the clip together. A copper strip hangs in glass B, a black wire goes from it to a meter for volts, and a red wire goes from the meter to the clip of B.")
def clips(c):
    page(c, FULL, 3.1)
    y0, water, rim = 1.55, 3.5, 4.4
    plate(c, 0.3, y0 - 0.25, 13.1, y0 - 0.05, "#A8A29E")
    for k, words in enumerate(("water", "salt", "soda", "salt, zinc")):
        x = 0.75 + 3.2 * k
        liquid(c, x, y0, x + 2.3, water)
        vessel(c, x, y0, x + 2.3, rim)
        r = x + 2.3
        c.path([(r - 0.55, 2.35), (r - 0.55, 2.2), (r - 0.4, 2.1), (r - 0.25, 2.2), (r - 0.25, rim + 0.05), (r - 0.12, rim + 0.2), (r + 0.1, rim + 0.2), (r + 0.22, rim + 0.05), (r + 0.22, 3.75),
                (r + 0.36, 3.65), (r + 0.48, 3.75), (r + 0.48, 4.0)], width=1.5, color=METAL, layer=MARK)
        c.text((x + 1.15, 0.9), STRUT + r"\textbf{" + "ABCD"[k] + "}")
        c.text((x + 1.15, 0.4), STRUT + words)
        if k == 1:
            plate(c, x + 0.35, 2.1, x + 0.65, 5.0, COPPER)
            cu, clip = (x + 0.5, 5.0), (r, rim + 0.2)
        if k == 3:
            plate(c, r - 1.05, 2.0, r - 0.68, 4.95, ZINC)
            c.path([(r - 1.3, 3.8), (r - 0.05, 3.8), (r - 0.05, 4.05), (r - 1.3, 4.05)], closed=True, width=0.7, fill="#E7C9A0", layer=MARK)
            c.text((r - 0.87, 4.95), STRUT + "zinc", pos="above", gap=2)
            c.segment((r - 1.75, 5.45), (r - 1.2, 4.08), width=0.6, color="muted")
            c.text((r - 1.75, 5.45), STRUT + "peg", pos="above", gap=1)
    top = 6.6
    c.path([cu, (cu[0], top), (5.0, top)], width=1.1)
    c.path([clip, (clip[0], top), (5.9, top)], width=1.1, color=RED)
    dial(c, 5.45, top, "", 0.45)
    c.text((cu[0] - 0.1, 5.8), STRUT + "black wire", pos="left", gap=2)
    c.text((clip[0] + 0.1, 5.8), STRUT + "red wire", pos="right", color=RED, gap=2)
    c.text((cu[0] - 0.2, 4.75), STRUT + "copper", pos="left", gap=1)
