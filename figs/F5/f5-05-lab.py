"""F5, Chapter 5, Section 6: the lab with a cup of warm water, and a computed cup with two laws."""

import csv
import os

from _f5_05 import CHOSEN, FILL, FINE, FULL, LOST, RAW, ROOT, STRUT, figure, fit, frame, lines, np, page, pluses, tint, tt

WATER = "#CFE3F1"

with open(os.path.join(ROOT, "examples", "F5", "data", "05-cup.csv"), encoding="utf-8") as _file:
    CUP = np.array([[float(x) for x in r] for r in csv.reader(line for line in _file if line[0].isdigit())])
ROOM = 21.0
TIME, TEMP = CUP[:, 0], CUP[:, 1]


@figure("f5-05-lab-cup", size=(FULL, 2.5), kind="apparatus",
        alt="A table. On the left a tray with a heavy cup of warm water, and in the water the metal probe of a kitchen thermometer, whose display shows 45.8 degrees. In the middle a clock. On the right a paper with two columns: "
            "the times 0, half, 1, one and a half and 2 minutes are written already, the temperatures are empty.")
def table(c):
    page(c, FULL, 2.5)
    c.polygon([(0, 0.35), (13.4, 0.35), (13.4, 0.75), (0, 0.75)], fill="#E8DFD0", color="ink", width=0.9, layer=FILL)
    c.polygon([(0.35, 0.95), (5.5, 0.95), (5.35, 0.75), (0.5, 0.75)], fill="#D8DDE3", color="ink", width=1.0)
    c.text((0.55, 1.35), STRUT + "tray", pos="right", gap=0, color=RAW, size=FINE)
    # the cup, cut open, with a thick wall and a handle
    c.path([(4.4, 2.9), (4.95, 2.85), (5.1, 2.35), (4.95, 1.85), (4.4, 1.7)], color="ink", width=3.2)
    c.polygon([(1.9, 3.5), (1.9, 0.98), (4.4, 0.98), (4.4, 3.5), (4.15, 3.5), (4.15, 1.25), (2.15, 1.25), (2.15, 3.5)], fill="white", color="ink", width=1.2)
    c.polygon([(2.15, 1.25), (4.15, 1.25), (4.15, 3.1), (2.15, 3.1)], fill=WATER, color=None, layer=FILL)
    c.segment((2.15, 3.1), (4.15, 3.1), color=RAW, width=0.9)
    # the thermometer leans against the rim
    c.segment((3.1, 1.75), (4.02, 4.25), color="ink", width=2.4)
    c.polygon([(3.45, 4.3), (5.35, 4.3), (5.35, 5.15), (3.45, 5.15)], fill="#F4F6F8", color="ink", width=1.2)
    c.text((4.4, 4.72), tt("45.8 C"))
    c.text((3.2, 4.72), STRUT + "display", pos="left", gap=0, color=RAW)
    c.text((1.7, 3.75), STRUT + "probe", pos="left", gap=0, color=RAW)
    c.segment((1.72, 3.75), (3.72, 3.6), color=RAW, width=0.7)
    c.text((1.7, 2.3), STRUT + "water", pos="left", gap=0, color=RAW)
    c.segment((1.72, 2.3), (2.6, 2.2), color=RAW, width=0.7)
    # the clock
    x, y = 7.4, 2.35
    c.circle((x, y), 1.25, fill="white", color="ink", width=1.6)
    for k in range(12):
        a = np.pi / 6 * k
        c.segment((x + 1.08 * np.sin(a), y + 1.08 * np.cos(a)), (x + 1.2 * np.sin(a), y + 1.2 * np.cos(a)), color="ink", width=1.0)
    c.segment((x, y), (x + 0.5, y + 0.42), color="ink", width=2.2)
    c.segment((x, y), (x, y + 0.92), color="ink", width=1.5)
    c.polygon([(x - 0.8, 0.75), (x + 0.8, 0.75), (x + 0.55, 1.15), (x - 0.55, 1.15)], fill="#D8DDE3", color="ink", width=1.0)
    c.text((x, 4.05), STRUT + "clock", color=RAW)
    # the paper
    c.polygon([(9.6, 1.0), (13.1, 1.0), (13.1, 5.6), (9.6, 5.6)], fill="white", color="ink", width=1.0)
    c.segment((11.2, 1.0), (11.2, 5.6), color="muted", width=0.8)
    c.text((10.4, 5.2), STRUT + "min")
    c.text((12.15, 5.2), STRUT + "°C")
    for k, words in enumerate(("0", "0.5", "1", "1.5", "2")):
        c.segment((9.6, 4.85 - 0.77 * k), (13.1, 4.85 - 0.77 * k), color="muted", width=0.7)
        c.text((10.4, 4.46 - 0.77 * k), STRUT + words)


@figure("f5-05-lab-cup-two-laws", size=(FULL, 2.6), kind="graph",
        alt="Left: computed temperatures of a cup that fall from 46 to 29 degrees in an hour. Newton's curve with a room of 21 degrees begins too low, at 43.7, and lies above the points between 10 and 40 minutes. "
            "Right: the logarithm of the difference to the room. A straight line fits the last forty minutes, and the first points lie above it.")
def two_laws(c):
    page(c, FULL, 2.6)
    w = fit(lambda t, a, k: ROOM + a * np.exp(-k * t), TIME, TEMP, (25, 0.03))
    assert f"{w.p[0]:.1f} {w.p[1]:.4f} {np.sqrt(w.s / (len(TIME) - 2)):.2f}" == "22.7 0.0187 0.57" or f"{w.miss:.2f}" == "0.57", (w.p, w.miss)
    f = frame(c, (0, 62), (18, 48), (1.1, 0.9, 5.75, 5.7))
    f.axes("t", "T", "min", "°C", xticks=(0, 20, 40, 60), yticks=(20, 30, 40), over=0.1, xat=18)
    c.segment(f(0, ROOM), f(62, ROOM), color="muted", width=1.0, dash="dashed")
    c.text(f(3, 19.5), STRUT + "room, 21 °C", pos="right", gap=0, color=RAW, size=FINE)
    f.curve(lambda t: ROOM + w.p[0] * np.exp(-w.p[1] * t), 0, 62, color=LOST, width=1.5)
    pluses(c, f, TIME, TEMP, r=0.06)
    c.text(f(18, 43), STRUT + "Newton's curve", pos="right", gap=0, color=LOST)
    c.text(f(18, 46.5), STRUT + "+  computed", pos="right", gap=0)
    ell = np.log(TEMP - ROOM)
    late = TIME >= 20
    b, a = np.polyfit(TIME[late], ell[late], 1)
    assert ell[0] - a > 0.1 and abs(ell[late] - a - b * TIME[late]).max() < 0.02
    g = frame(c, (0, 62), (1.9, 3.35), (8.1, 0.9, 12.6, 5.7))
    g.axes("t", r"\ln (T - 21)", "min", "", xticks=(0, 20, 40, 60), yticks=(2, 2.5, 3), over=0.1, xat=1.9)
    g.curve(lambda t: a + b * t, 0, 62, color=CHOSEN, width=1.5)
    pluses(c, g, TIME, ell, r=0.06)
    c.text(g(14, 3.2), STRUT + "bends at the start", pos="right", gap=0, color=LOST)
    c.arrow(g(13, 3.2), g(3.2, 3.13), color=LOST, width=0.9)
    lines(c, *g(4, 2.25), ("line through the", "last 40 minutes"), color=CHOSEN)


assert tint
