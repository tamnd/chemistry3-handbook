"""A2, Chapter 10, fig:crs-three-views. Two protons that talk, a spot in a map, a joint on the board."""

from _a2_10 import COSY, FULL, GREY, PROTON, STRUT, WRONG, Axis, bend, card, figure, molecules, page, pin, spots, thread
from chb.figlib import elements


@figure("a2-10-three-views-map", size=(FULL, 2.6), aspect="auto", kind="three-views",
        alt="Three frames. What the particles do: two carbon atoms with one hydrogen atom each, and a blue arrow from hydrogen to "
            "hydrogen along the three bonds between them. What you see: a map with a at 1.06 and b at 2.45 on the diagonal and one "
            "spot at 1.06/2.45. What you write: two cards, CH3 and CH2, with a thread.")
def three(c):
    page(c, FULL, 2.6)
    for k, words in enumerate(("What the particles do", "What you see", "What you write")):
        x0 = 0.05 + 4.52 * k
        c.rounded_rect(x0, 0.05, x0 + 4.32, 5.95, 0.15, color=GREY, width=0.8, fill="white")
        c.text((x0 + 2.16, 6.27), STRUT + words)
    c.fixed = 1.0
    a, b, h1, h2 = (1.45, 2.6), (3.0, 2.6), (0.95, 3.95), (3.5, 3.95)
    for p, q in ((a, b), (a, h1), (b, h2)):
        c.segment(p, q, color="ink", width=2.4)
    for p in (a, b):
        elements.atom(c, p, "C", 0.4)
    for p in (h1, h2):
        elements.atom(c, p, "H", 0.3)
    c.path(bend(h1, h2, 0.55, (0.38, 0.38)), color=COSY, width=1.7, arrow="<->")
    c.text((0.6, 3.5), STRUT + "a", color=PROTON)
    c.text((3.88, 3.5), STRUT + "b", color=PROTON)
    c.text((2.21, 1.35), STRUT + "H, C, C, H:")
    c.text((2.21, 0.85), STRUT + "three bonds")
    x0, x1, y0, y1 = 5.2, 8.45, 1.45, 4.7
    across, down = Axis([(2.8, 0.7, x0, x1)]), Axis([(0.7, 2.8, y1, y0)])
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=0.7, fill="white")
    c.segment((x0, y0), (x1, y1), color=GREY, width=0.5, dash="dashed")
    spots(c, across, down, ((1.06, 1.06), (2.45, 2.45)), COSY, 0.13, ring=True)
    spots(c, across, down, ((1.06, 2.45),), COSY, 0.15)
    for v, n in ((1.06, "a"), (2.45, "b")):
        c.text((across.at(v), y1 + 0.3), STRUT + n, color=PROTON)
        c.text((x0 - 0.22, down.at(v)), STRUT + n, color=PROTON)
    c.text((6.73, 0.85), STRUT + "a spot at 1.06/2.45")
    p = card(c, 10.35, 3.6, 1.6, 1.2)
    q = card(c, 12.2, 2.5, 1.6, 1.2)
    c.text((10.35, 3.6), STRUT + r"CH$_3$", size="large")
    c.text((12.2, 2.5), STRUT + r"CH$_2$", size="large")
    thread(c, p, q, colour=WRONG, ends=((10.95, 4.0), (12.2, 2.95)))
    c.text((11.25, 1.35), STRUT + "one joint,")
    c.text((11.25, 0.85), STRUT + "held by one thread")
