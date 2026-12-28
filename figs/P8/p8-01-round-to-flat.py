from _p8 import GREY, METAL, STRUT, body, both, page
from _p8_drop import lying

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p8-01-round-to-flat", size=(FULL, 1.75), kind="drawing",
        alt="Six drops on a flat table from the side, on one scale. Those of 1, 2 and 3 millimetres are nearly balls. The one of 5 is "
            "flatter. Those of 10 and 20 millimetres are wide puddles of nearly the same height, 5.3 and 5.7 millimetres.")
def round_to_flat(c):
    page(c, FULL, 1.75)
    k, base, x = 0.165, 1.25, 0.4
    high = {}
    for d in (1, 2, 3, 5, 10, 20):
        o = lying(d)
        w = max(r for r, _ in o)
        high[d] = o[0][1]
        x += k * w
        body(c, both(o, x, base, k), width=1.1)
        c.text((x, base - 0.45), STRUT + f"{d}" + (" mm" if d > 2 else ""))
        x += k * w + (0.6 if d < 5 else 0.5)
    assert abs(high[5] - 3.7) < 0.06 and abs(high[10] - 5.25) < 0.01 and abs(high[20] - 5.7) < 0.06
    c.segment((0.15, base), (13.3, base), color=METAL, width=1.4)
    y = base + k * high[20]
    c.segment((0.15, y), (13.3, y), color=GREY, width=0.6, dash="dashed")
    c.text((0.2, y + 0.1), STRUT + "5.7 mm", pos="above right", color=GREY, gap=1)
    c.segment((11.2, 3.4), (11.2 + 5 * k, 3.4), color="ink", width=1.6)
    c.text((11.2 + 2.5 * k, 3.4), STRUT + "5 mm", pos="above", gap=2)
