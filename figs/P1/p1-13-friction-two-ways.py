"""P1, Chapter 13, fig:gas-friction-two-ways. The plunger rubs against the motion, so the same books give two volumes."""

from _p1_13 import AIR, MARK, PUSH
from _p1_13_books import IN, OUT, clay, stand

from chb.figlib import FULL, figure

KG = 1
assert (IN[2], OUT[1]) == (6.9, 6.0)


@figure("p1-13-friction-two-ways", size=(FULL, 2.5), kind="drawing",
        alt="The same syringe on end two times, with 1 kg on it. Left: the plunger came down, the friction pushes up, and the "
            "air has 6.9 mL. Right: the plunger came up, the friction pushes down, and the air has 6.0 mL.")
def friction(c):
    for x, ml, way, words in ((5.0, IN[2], 1, "after a smaller load"), (21.0, OUT[1], -1, "after a larger load")):
        c.segment((x - 4.5, 0), (x + 6.5, 0), width=1.4)
        clay(c, x, 0, w=4.4, h=1.7)
        top = stand(c, x, 1.75, ml)
        c.arrow((x, top + 2.4), (x, top + 0.15), color=PUSH, width=1.8)
        c.text((x + 0.4, top + 1.7), f"{KG} kg", color=PUSH, pos="right")
        y = 1.75 + ml * 0.6056
        c.arrow((x - 1.5, y + 0.2 - 0.9 * way), (x - 1.5, y + 0.2 + 0.9 * way), color=MARK, width=1.8)
        c.text((x - 1.9, y + 0.2), "friction", color=MARK, pos="left")
        c.arrow((x + 2.0, y + 4.6 + 0.8 * way), (x + 2.0, y + 4.6 - 0.8 * way), color="ink", width=1.0)
        c.text((x + 2.4, y + 4.6), "came down" if way > 0 else "came up", pos="right")
        c.text((x + 1.2, y - 0.1), f"{ml:.1f} mL", color=AIR, pos="right")
        c.text((x + 1.0, -1.0), words, pos="center")
