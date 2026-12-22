"""F1, Chapter 5, fig:are-below. The current of a cell that drives a lamp, rests, and is charged."""

from _f1_05 import AREA, GAP

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

OUT, IN = 0.40 * 1800, 0.30 * 1200
assert (round(OUT), round(IN), round(OUT - IN), round(OUT + IN)) == (720, 360, 360, 1080)


@figure("f1-05-below-the-axis", size=(FULL, 3.3), kind="graph",
        alt="The current out of a cell over 60 minutes. For 30 minutes it is 0.40 ampere, a green box of 720 coulombs above the "
            "axis. For ten minutes it is zero. For 20 minutes it is minus 0.30 ampere, a red box of 360 coulombs below the axis. "
            "Above the graph stand three circuits: cell and lamp, an open switch, cell and charger with the current turned round.")
def below_the_axis(c):
    f = ph.Frame(c, (0, 60), (-0.42, 0.5), box=(0, 0, 14.8, 5.4))
    c.polygon([f(0, 0), f(30, 0), f(30, 0.4), f(0, 0.4)], fill=tint(AREA, 0.6), color=AREA, width=1.0)
    c.polygon([f(40, 0), f(60, 0), f(60, -0.3), f(40, -0.3)], fill=tint(GAP, 0.65), color=GAP, width=1.0)
    c.arrow(f(0, -0.42), (f(0, 0)[0], 5.9), width=0.9)
    c.arrow(f(0, 0), (15.4, f(0, 0)[1]), width=0.9)
    for y in (-0.4, -0.2, 0, 0.2, 0.4):
        c.segment(f(0, y), (-0.12, f(0, y)[1]), width=0.7)
        c.text((-0.22, f(0, y)[1]), f"{y:.1f}".replace("-", "−") if y else "0", pos="left", gap=0)
    for t in (10, 20, 30, 40, 50, 60):
        x, y = f(t, 0)
        c.segment((x, y), (x, y - 0.12), width=0.7)
        if t <= 30:
            c.text((x, y - 0.2), str(t), pos="below", gap=0)
        else:
            c.text((x, y + 0.2), str(t), pos="above", gap=0)
    c.text(f(15, 0.2), "+720 C", pos="center", color=AREA)
    c.text(f(50, -0.15), "−360 C", pos="center", color=GAP)
    c.text((0.25, 5.85), "current out of the cell (A)", pos="right", gap=0)
    c.text((15.4, 0.2), "time (min)", pos="left", gap=0)
    for t, kind in ((15, "lamp"), (35, "rest"), (50, "charger")):
        x, y = f(t, 0)[0], 6.9
        w = 1.05
        ph.battery(c, (x - w, y), (x + w, y), signs=False)
        c.path([(x - w, y), (x - w, y + 1.5), (x - 0.5, y + 1.5)], width=0.9)
        c.path([(x + w, y), (x + w, y + 1.5), (x + 0.5, y + 1.5)], width=0.9)
        if kind == "lamp":
            ph.lamp(c, (x - 0.5, y + 1.5), (x + 0.5, y + 1.5), r=0.26)
            c.arrow((x + w + 0.25, y + 0.35), (x + w + 0.25, y + 1.2), color=AREA, width=1.4)
        elif kind == "rest":
            ph.switch(c, (x - 0.5, y + 1.5), (x + 0.5, y + 1.5))
        else:
            c.rounded_rect(x - 0.5, y + 1.2, x + 0.5, y + 1.8, 0.08, fill="white", width=0.9)
            c.arrow((x + w + 0.25, y + 1.2), (x + w + 0.25, y + 0.35), color=GAP, width=1.4)
        c.text((x, y + 0.75), {"lamp": "lamp on", "rest": "off", "charger": "charger"}[kind], pos="center")
