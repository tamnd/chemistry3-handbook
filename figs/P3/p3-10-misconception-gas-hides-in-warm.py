"""P3, Chapter 10, fig:mix-misconception-gas-hides-in-warm. One pot at two temperatures: what the water can hold, what comes out."""

from _p3 import page
from _p3_10 import SECOND, lines, oxygen, tint

from chb.figlib import FULL, figure

H = 2.6
HOLD = {20: 9.1, 35: 6.9}
assert round(oxygen(20), 1) == 9.1 and 6.9 < oxygen(35) < 6.95


@figure("p3-10-misconception-gas-hides-in-warm", size=(FULL, H), kind="drawing",
        alt="The same pot of water twice. At 20 degrees Celsius the water is clear and a bar beside it shows 9.1 milligrams of oxygen in a litre. At 35 degrees "
            "bubbles sit on the walls and rise, the bar has fallen to 6.9 milligrams, and the empty part of 2.2 milligrams has the words: this part comes out.")
def pot(c):
    page(c, FULL, H)
    scale = 0.44
    for k, t in enumerate((20, 35)):
        x0 = 0.6 + 6.7 * k
        c.path([(x0, 1.3), (x0 + 3.2, 1.3), (x0 + 3.2, 4.3), (x0, 4.3)], color=None, closed=True, fill=tint(SECOND, 0.8))
        c.segment((x0, 4.3), (x0 + 3.2, 4.3), color=SECOND, width=0.9)
        c.path([(x0, 5.1), (x0, 1.3), (x0 + 3.2, 1.3), (x0 + 3.2, 5.1)], width=1.6)
        for s in (-1, 1):
            c.segment((x0 + 1.6 + s * 1.6, 4.75), (x0 + 1.6 + s * 1.95, 4.75), width=2.6)
        if k:
            for (x, y), r in ((p, 0.07 + 0.03 * (i % 3)) for i, p in enumerate(
                    ((0.15, 1.7), (0.15, 2.4), (0.14, 3.2), (3.06, 1.9), (3.05, 2.8), (3.06, 3.6), (0.5, 1.42), (1.1, 1.42), (1.7, 1.42), (2.3, 1.42), (2.8, 1.42),
                     (0.9, 2.5), (1.5, 3.4), (2.2, 2.7), (2.6, 3.8), (1.2, 4.0), (1.9, 2.0)))):
                c.circle((x0 + x, y), r, color=SECOND, fill="white", width=0.7)
        c.text((x0 + 1.6, 5.75), f"{t} °C")
        b = x0 + 3.95
        c.path([(b, 1.3), (b + 0.6, 1.3), (b + 0.6, 1.3 + scale * HOLD[t]), (b, 1.3 + scale * HOLD[t])], closed=True, color=SECOND, fill=tint(SECOND, 0.45), width=0.8)
        c.text((b + 0.3, 0.85), f"{HOLD[t]}")
        if k:
            top = 1.3 + scale * HOLD[20]
            c.path([(b, 1.3 + scale * HOLD[t]), (b + 0.6, 1.3 + scale * HOLD[t]), (b + 0.6, top), (b, top)], closed=True, color=SECOND, dash="dashed", width=0.8)
            lines(c, (b + 0.75, (top + 1.3 + scale * HOLD[t]) / 2), ("2.2", "comes out"), "right")
    c.text((6.5, 0.3), "oxygen that the water can hold, mg in a litre")
