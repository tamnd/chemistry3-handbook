"""P2, Chapter 10, fig:sto-kettle. The kettle as a small cave: gas leaves, the stone settles at the heater."""

from _p2_10 import CLEAR, MARK, STONE, STONE_LINE, bar, dioxide, tint

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as pl

BEFORE, AFTER = 139, 20
assert BEFORE - AFTER == 119


@figure("p2-10-kettle", size=(FULL, 2.8), kind="apparatus",
        alt="Left a kettle in section with water, bubbles, a heater in its floor and a crust of limestone on the heater. Steam "
            "and carbon dioxide leave at the spout. Right two bars: cold water under soil gas holds 139 mg of limestone, water "
            "at 90 degrees in outside air 20 mg. The part between them, 119 mg, is the crust.")
def kettle(c):
    c.path([(1.4, 0.6), (9.6, 0.6), (9.2, 4.9), (1.8, 4.9)], closed=True, color=None, fill=CLEAR, layer=BACK)
    c.segment((1.8, 4.9), (9.2, 4.9), color="muted", width=0.7)
    c.path([(8.95, 6.9), (2.05, 6.9), (1.4, 0.2), (9.6, 0.2), (9.25, 4.6), (10.9, 7.0), (10.2, 7.0), (9.05, 5.6), (8.95, 6.9)],
           color="ink", width=1.3)
    c.path([(4.7, 6.9), (4.7, 7.25), (6.3, 7.25), (6.3, 6.9)], color="ink", width=1.0)
    c.path([(1.75, 6.2), (0.2, 5.9), (0.2, 1.9), (1.5, 1.6)], color="ink", width=2.4)
    c.path([(2.4, 0.7), (8.6, 0.7), (8.6, 0.95), (2.4, 0.95)], closed=True, color="ink", width=0.6, fill="#B3372B")
    c.path([(2.3, 0.95), (2.8, 1.25), (3.6, 1.12), (4.5, 1.32), (5.6, 1.15), (6.6, 1.34), (7.6, 1.14), (8.3, 1.28), (8.7, 0.95)],
           closed=True, color=STONE_LINE, width=0.8, fill=STONE)
    for x, y, r in ((3.2, 1.9, 0.14), (4.4, 2.6, 0.18), (5.4, 1.9, 0.14), (6.4, 3.0, 0.2), (7.6, 2.1, 0.15), (3.4, 3.6, 0.22),
                    (5.2, 4.0, 0.24), (7.7, 4.0, 0.22)):
        c.circle((x, y), r, color="muted", width=0.7, fill="white")
    dioxide(c, (11.5, 8.0), r=0.2, turn=30)
    dioxide(c, (12.3, 7.3), r=0.2, turn=-20)
    c.text((13.0, 7.8), "gas and steam", pos="right", gap=0)
    c.segment((8.4, 1.15), (11.2, 1.15), color="muted", width=0.7)
    c.text((11.4, 1.15), "crust", pos="right", gap=0)
    c.segment((8.4, 0.82), (10.6, 0.2), color="muted", width=0.7)
    c.text((10.8, 0.1), "heater", pos="right", gap=0)
    f = pl.Frame(c, (0, 2), (0, 150), box=(16.8, 0, 25.6, 6.4))
    f.axes("", "\\text{limestone}", yunit="\\text{mg for a litre}", xticks=[], yticks=[0, 50, 100, 150])
    bar(c, f, 0.25, 0, 0.85, BEFORE, tint(MARK, 0.55))
    bar(c, f, 1.2, 0, 1.8, AFTER, tint(MARK, 0.55))
    a, b = f(1.2, AFTER), f(1.8, BEFORE)
    c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, color=STONE_LINE, width=0.8, fill=STONE)
    c.text(f(0.55, BEFORE / 2), f"{BEFORE}")
    c.text(f(1.5, AFTER / 2), f"{AFTER}")
    c.text(f(1.5, 80), "crust, 119")
    c.text(f(0.55, -14), "cold")
    c.text(f(1.5, -14), "90 °C, no more gas")
