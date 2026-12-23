"""Q1, Chapter 5, fig:hat-box-against-coulomb. The floors and the levels of a box, a spring and an atom."""

from _q1_05 import INK, MOST, POTENTIAL, TOTAL, WALL, math, np, page, text, tint

from chb.figlib import FILL, figure

H = 2.8


@figure("q1-05-box-against-coulomb", size=(MOST, H), kind="graph",
        alt="Three ladders. In a box with upright walls the steps between the levels grow upward. In the round bowl of a spring they are equal. In the funnel of an atom they shrink upward, and the levels crowd below a grey band that begins "
            "at the energy zero.")
def ladders(c):
    page(c, MOST, H)
    y0, y1 = 1.0, 6.4
    a, b = 0.8, 3.3
    c.path([(a, y1), (a, y0), (b, y0), (b, y1)], color=POTENTIAL, width=1.8)
    for j in (1, 2, 3, 4):
        y = y0 + 0.31 * j * j
        c.segment((a, y), (b, y), color=TOTAL, width=1.6)
        text(c, b, y, str(j), INK, "right", gap=3)
    m, w = 6.0, 1.45
    c.path([(m + x, y0 + 2.45 * x * x) for x in np.linspace(-w, w, 60)], color=POTENTIAL, width=1.8)
    for v in range(5):
        y = y0 + 0.98 * (v + 0.5)
        x = math.sqrt((y - y0) / 2.45)
        c.segment((m - x, y), (m + x, y), color=TOTAL, width=1.6)
        text(c, m + x, y, str(v), INK, "right", gap=3)
    m, top, deep = 10.1, 5.75, 4.45
    c.path([(m - 1.85, top), (m + 1.85, top), (m + 1.85, y1), (m - 1.85, y1)], closed=True, color=None, fill=tint(TOTAL, 0.86), layer=FILL)
    text(c, m, (top + y1) / 2, "free", INK)
    k = 0.62
    for s in (-1, 1):
        c.path([(m + s * x, top - k / x) for x in np.linspace(k / (top - y0), 1.85, 80)], color=POTENTIAL, width=1.8)
    for n in range(1, 9):
        y = top - deep / n ** 2
        x = min(1.85, k / (top - y))
        c.segment((m - x, y), (m + x, y), color=TOTAL, width=1.6 if n < 5 else 0.8)
        if n < 4:
            text(c, m + (x if n < 3 else 1.85), y, str(n), INK, "right", gap=3)
    c.segment((m - 1.85, top), (m + 1.85, top), color=WALL, width=0.7, dash="dashed")
    for x, a, b in ((2.05, "a box", "steps grow"), (6.0, "a spring", "steps are equal"), (10.1, "an atom", "steps shrink")):
        text(c, x, 0.65, a, INK, size="small")
        text(c, x, 0.2, b, INK)
