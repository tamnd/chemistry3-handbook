"""S13, Chapter 1, fig:ray-problem-three-bends. Three paths between two plates; the shifts are 2, 4 and 8 mm at the scale."""

from _s13_01 import WIDE, bend, figure, page, plate

SHIFT = {"P": 2, "R": 4, "Q": 8}
DASH = {"P": "dashed", "R": "dotted", "Q": None}


@figure("s13-01-problem-three-bends", size=(WIDE, 2.2), kind="graph",
        alt="Three paths start together, run between a minus plate below and a plus plate above, and bend upward. At a scale in millimetres "
            "P ends at 2, R at 4 and Q at 8.")
def bends(c):
    page(c, WIDE, 2.2)
    x0, x1, end, y, mm = 1.6, 4.4, 8.8, 1.3, 0.42
    plate(c, x0, x1, 3.2, sign=1)
    plate(c, x0, x1, 0.45, sign=-1)
    c.segment((0.4, y), (x0, y), color="ink", width=1.4)
    c.segment((x0, y), (end, y), color="light", width=0.7)
    for name, d in SHIFT.items():
        path = bend(x0, x1, y, d * mm / (end - (x0 + x1) / 2), end)
        c.path(path, color="ink", width=1.4, **({"dash": DASH[name]} if DASH[name] else {}))
        c.text((end + 0.75, y + d * mm), name, pos="right", gap=0)
    c.segment((end, y - 0.2), (end, y + 9.3 * mm), color="ink", width=0.9)
    for k in range(10):
        c.segment((end, y + k * mm), (end + (0.22 if k % 2 == 0 else 0.13), y + k * mm), color="ink", width=0.8)
        if k % 2 == 0:
            c.text((end + 0.22, y + k * mm), str(k), pos="right", gap=2)
    c.text((end, y - 0.25), "mm", pos="below", gap=2)
