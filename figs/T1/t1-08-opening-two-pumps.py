"""T1, Chapter 8, the first page. A tyre pump and a garden pump as a camera for heat would show them. A drawing, no photograph."""

import math

from _t1 import page, words

from chb.figlib import BACK, FULL, MARK, figure

COLOURS = "real"
H = 2.75
HEAT = [(0.0, (24, 18, 62)), (0.25, (76, 29, 120)), (0.5, (190, 50, 90)), (0.75, (240, 130, 40)), (1.0, (255, 226, 120))]


def heat(t):
    """The colour of a camera for heat: from dark blue for cold to light yellow for warm."""
    for (a, p), (b, q) in zip(HEAT, HEAT[1:]):
        if t <= b:
            k = (t - a) / (b - a)
            return "#" + "".join(f"{round(u + k * (v - u)):02X}" for u, v in zip(p, q))
    return "#FFE278"


@figure("t1-08-opening-two-pumps", size=(FULL, H), kind="drawing",
        alt="A drawing of two pictures from a camera for heat. Left a bicycle pump whose lower end is light yellow, so it is warm, and whose upper end is dark. Right a garden hand pump that is dark all over, as cold as the water that runs from it. On both handles the hands are orange. A bar beside them goes from cold to warm.")
def way(c):
    page(c, FULL, H)

    def shape(pts, t, layer=None):
        kw = {"layer": layer} if layer is not None else {}
        c.path(pts, closed=True, color=None, fill=heat(t), **kw)

    def box(x0, y0, x1, y1, t):
        shape([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], t)

    def oval(x, y, a, b, t):
        shape([(x + a * math.cos(math.pi * k / 20), y + b * math.sin(math.pi * k / 20)) for k in range(40)], t)

    for x0, x1, name in ((0.1, 5.75, "Pump for a tyre"), (6.05, 11.7, "Pump for water")):
        c.path([(x0, 0.15), (x1, 0.15), (x1, 6.2), (x0, 6.2)], closed=True, color="ink", width=0.8, fill=heat(0.04), layer=BACK)
        words(c, (x0 + x1) / 2, 6.55, name)
        box(x0 + 0.04, 0.19, x1 - 0.04, 0.62, 0.14)
    # the pump for a tyre
    x = 1.75
    n = 24
    for k in range(n):                                       # the cylinder, warm at its lower end
        y0 = 0.85 + 2.75 * k / n
        box(x - 0.24, y0, x + 0.24, y0 + 2.75 / n + 0.02, 0.2 + 0.78 * math.exp(-3.2 * k / n))
    box(x - 0.6, 0.62, x + 0.6, 0.85, 0.5)
    box(x - 0.06, 3.6, x + 0.06, 5.0, 0.26)
    box(x - 0.8, 5.0, x + 0.8, 5.2, 0.24)
    oval(x - 0.52, 5.14, 0.27, 0.22, 0.75)
    oval(x + 0.52, 5.14, 0.27, 0.22, 0.75)
    hose = [(x + 0.24 + 1.02 * k / 30, 1.0 + 0.35 * math.sin(math.pi * k / 30) + 0.1 * k / 30) for k in range(31)]
    c.path(hose, color=heat(0.62), width=2.6)
    wx, wy = 4.1, 1.72
    ring = lambda r: [(wx + r * math.cos(math.pi * k / 40), wy + r * math.sin(math.pi * k / 40)) for k in range(81)]
    c.path(ring(1.0), color=heat(0.3), width=8)
    c.path(ring(0.8), color=heat(0.2), width=1.4)
    for k in range(8):
        a = math.pi * k / 4 + 0.2
        c.segment((wx, wy), (wx + 0.8 * math.cos(a), wy + 0.8 * math.sin(a)), color=heat(0.2), width=0.8)
    # the pump for water
    x = 8.0
    t = 0.17
    box(x - 0.45, 0.62, x + 0.45, 0.8, t)
    box(x - 0.24, 0.8, x + 0.24, 3.7, t)
    box(x - 0.36, 3.3, x + 0.36, 4.05, t)
    shape([(x + 0.24, 2.55), (x + 1.25, 2.55), (x + 1.25, 2.1), (x + 1.5, 2.1), (x + 1.5, 2.85), (x + 0.24, 2.85)], t)
    box(x - 0.05, 4.05, x + 0.05, 4.6, t)
    shape([(x + 0.3, 4.35), (x - 1.35, 5.1), (x - 1.42, 4.95), (x + 0.22, 4.18)], 0.2)
    oval(x - 1.25, 5.02, 0.27, 0.22, 0.75)
    box(x + 1.3, 1.0, x + 1.46, 2.1, t)
    shape([(x + 0.85, 0.62), (x + 1.95, 0.62), (x + 2.1, 1.75), (x + 0.7, 1.75)], 0.22)
    shape([(x + 0.8, 1.0), (x + 1.98, 1.0), (x + 2.05, 1.4), (x + 0.75, 1.4)], t)
    # the bar beside them
    for k in range(40):
        y0 = 1.2 + 3.6 * k / 40
        c.path([(12.15, y0), (12.5, y0), (12.5, y0 + 0.11), (12.15, y0 + 0.11)], closed=True, color=None, fill=heat(k / 39))
    c.path([(12.15, 1.2), (12.5, 1.2), (12.5, 4.82), (12.15, 4.82)], closed=True, width=0.7, layer=MARK)
    words(c, 12.33, 5.15, "warm")
    words(c, 12.33, 0.85, "cold")
