"""P3, Chapter 9, fig:ice-pot. A pressure cooker, cut open, with its valve and what the water in it has."""

from _p3_09 import GAS, HEAT, POOL, STEAM, STEEL, WATER, bubble, flame, page, rect, thermo, words

from chb.figlib import WIDE, figure


@figure("p3-09-pressure-pot", size=(WIDE, 2.9), aspect="auto", kind="apparatus",
        alt="A thick pot with a locked lid over a flame. Water with bubbles stands in it, steam over the water. A weight sits on a small hole in the lid and lets a little steam out at 2.0 bar. The thermometer shows 120 degrees.")
def cooker(c):
    page(c, WIDE, 2.9)
    x0, x1, y0, y1 = 1.6, 6.8, 1.6, 4.9
    rect(c, x0, y0, x1, y1, STEEL, "ink", 1.0)
    rect(c, x0 + 0.25, y0 + 0.25, x1 - 0.25, y1, GAS, "ink", 0.7)
    rect(c, x0 + 0.25, y0 + 0.25, x1 - 0.25, 3.3, POOL, None)
    c.segment((x0 + 0.25, 3.3), (x1 - 0.25, 3.3), color=WATER, width=1.0)
    c.path([(x0 - 0.15, y1), (x0 - 0.15, y1 + 0.3), (x0 + 0.5, y1 + 0.55), (3.9, y1 + 0.6), (3.9, y1 + 0.35), (x0 + 0.6, y1 + 0.3), (x0 + 0.3, y1)], closed=True, fill=STEEL, color="ink", width=1.0)
    c.path([(x1 + 0.15, y1), (x1 + 0.15, y1 + 0.3), (x1 - 0.5, y1 + 0.55), (4.1, y1 + 0.6), (4.1, y1 + 0.35), (x1 - 0.6, y1 + 0.3), (x1 - 0.3, y1)], closed=True, fill=STEEL, color="ink", width=1.0)
    for s, x in ((-1, x0), (1, x1)):
        rect(c, min(x, x + 0.35 * s), y1 - 0.25, max(x, x + 0.35 * s), y1 + 0.12, "#374151", "ink", 0.8)
        rect(c, min(x, x + 1.1 * s), 4.1, max(x, x + 1.1 * s), 4.4, "#374151", "ink", 0.8)
    rect(c, 3.7, y1 + 0.72, 4.3, y1 + 1.4, "#6B7280", "ink", 0.9)
    for s in (-1, 1):
        c.path([(4.0 + 0.12 * s, y1 + 0.66), (4.0 + 0.55 * s, y1 + 0.8), (4.0 + 0.9 * s, y1 + 1.2)], color=STEAM, width=1.3, smooth=True, arrow="->")
    for u, v, q in ((2.4, 2.3, 0.12), (3.1, 2.8, 0.15), (3.9, 2.25, 0.13), (4.6, 2.9, 0.16), (5.9, 2.4, 0.13), (2.7, 3.05, 0.1), (5.2, 2.2, 0.1)):
        bubble(c, u, v, q)
    thermo(c, 5.5, 2.75, 4.75, 0.7)
    for x in (3.0, 4.2, 5.4):
        flame(c, x, 0.5, 0.85, "#3B82F6", "#BFDBFE")
    words(c, 3.3, 4.3, "steam", STEAM)
    words(c, 8.2, 5.95, "2.0 bar", STEAM, pos="right", size="normalsize")
    words(c, 8.2, 5.4, "the valve opens", "mutedtext", pos="right")
    words(c, 8.2, 3.4, "120 °C", HEAT, pos="right", size="normalsize")
    words(c, 8.2, 2.85, "and no more", "mutedtext", pos="right")
