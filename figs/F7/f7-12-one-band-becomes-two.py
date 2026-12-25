"""F7, Chapter 12, fig:brk-one-band. The measured places of methane and of chloromethane, from data/F7/fundamentals and data/F7/chloromethane-bands."""

import csv

from _f7_08 import MEASURED
from _f7_12 import DARK, DATA, MIRROR, TURN, VIOLET, ball, bond, page, paint, row, way

from chb.figlib import FULL, figure

COLOR = {"A1": MIRROR, "E": TURN, "T2": VIOLET}
SIZE = {"A1": 1, "E": 2, "T2": 3}


@figure("f7-12-one-band-becomes-two", size=(FULL, 3.4), kind="spectrum",
        alt="Two rulers of wave numbers from 600 to 3200. On the upper one stand the four places of methane: 1306 T2, 1534 E, 2917 A1 and 3019 T2. On the lower one stand the six places of chloromethane: 732 A1, 1015 E, 1355 A1, 1455 E, 2966 A1 and 3042 E. The bars of T2 are three units long, those of E two and those of A1 one.")
def bands(c):
    page(c, FULL, 3.4)
    with open(next((DATA / "chloromethane-bands" / "extract").glob("*.csv")), encoding="utf-8") as f:
        chloro = [(r["row"], float(r["wavenumber_cm-1"])) for r in csv.DictReader(f)]
    methane = [(r, float(x)) for r, places in MEASURED["methane"].items() for x in places]
    assert way("Td", "T2", "C3v") == {"A1": 1, "E": 1} and way("Td", "E", "C3v") == {"E": 1}
    assert sum(SIZE[r] for r, _ in chloro) == sum(SIZE[r] for r, _ in methane) == 9

    def x(v):
        return 2.8 + (13.1 - 2.8) * (v - 600) / 2600
    for y, data in ((5.0, methane), (1.15, chloro)):
        c.segment((x(600), y), (x(3200), y), color=DARK, width=1.1)
        for v in range(1000, 3001, 500):
            c.segment((x(v), y), (x(v), y - 0.12), color=DARK, width=0.9)
            c.text((x(v), y - 0.38), str(v), size="footnotesize", color="mutedtext")
        for r, v in data:
            h = 0.62 * SIZE[r]
            c.segment((x(v), y), (x(v), y + h), color=COLOR[r], width=3.2)
            right = v in (3019, 3042, 1534, 1455)
            c.label((x(v) + (0.1 if right else -0.1), y + h + 0.05), row(r), pos="right" if right else "left", gap=0, size="small", color=COLOR[r])
            c.text((x(v) + (0.1 if right else -0.1), y + h - 0.36), f"{v:g}", pos="right" if right else "left", gap=0, size="footnotesize")
    c.label((13.2, 0.35), r"\text{cm}^{-1}", pos="left", gap=0, size="small")
    for y, first in ((6.2, ("#E2E8F0", 0.24, 1.0)), (2.35, ("#86EFAC", 0.36, 1.35))):
        v = (30, 12, 0.85, (1.2, y))
        parts = ball(c, v, (0, 0, 0), 0.32, fill="#64748B", edge=DARK)
        for k, p in enumerate(((0, 0, 1), (0.94, 0, -0.33), (-0.47, 0.82, -0.33), (-0.47, -0.82, -0.33))):
            fill, r, far = first if k == 0 else ("#E2E8F0", 0.24, 1.0)
            q = tuple(far * a for a in p)
            parts += bond(c, v, (0, 0, 0), q) + ball(c, v, q, r, fill=fill, edge=DARK)
        paint(parts)
