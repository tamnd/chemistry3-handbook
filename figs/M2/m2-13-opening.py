"""M2, Chapter 13: the family of the perovskites, and strontium titanate in three views (record 9006864)."""

from _m2_13 import *  # noqa: F403
from _m2_13 import FULL, GREY, LARGE, NIGHT, ONE, SMALL, THREE, W, WRONG, Solid, big, lines, octas, page, panels, tint, words
from chb.figlib import figure

LEAVES = (("ReO$_3$", "an empty room", GREY), ("SrTiO$_3$", "a straight cube", ONE), ("BaTiO$_3$", "stores charge", WRONG), ("MgSiO$_3$", "deep in the Earth", SMALL),
          ("CaSnO$_3$", "named after a researcher", THREE), ("halides with iodide", "light into current", "#CA8A04"), ("YBa$_2$Cu$_3$O$_7$", "current without loss", LARGE))


@figure("m2-13-opening-family-tree", size=(FULL, 3.6), kind="drawing",
        alt="A family tree. At the root on the left the mineral perovskite, calcium titanate, with a picture of its frame of octahedra. Seven branches lead to relatives: rhenium trioxide, an empty room; strontium titanate, a straight cube; barium titanate, stores charge; magnesium silicate, deep in the Earth; calcium stannate, named after a researcher; halides with iodide, light into current; and an oxide of yttrium, barium and copper, current without loss.")
def tree(c):
    page(c, FULL, 3.6)
    s = Solid(c, (2.55, 5.0), 1.75, 22, 16)
    octas(s, (0, 1), (0, 1), (0, 1), opacity=0.55)
    big(s, (0.5, 0.5, 0.5), 0.2, up=3)
    s.paint()
    words(c, 2.55, 1.55, r"\textbf{perovskite}")
    words(c, 2.55, 1.0, "CaTiO$_3$, a mineral")
    words(c, 2.55, 0.5, "since 1839")
    c.segment((4.6, 4.55), (5.3, 4.55), color=SMALL, width=2.2)
    top = 8.45
    for i, (name, gift, col) in enumerate(LEAVES):
        y = top - i * 1.3
        c.path([(5.3, 4.55), (5.3, y), (5.85, y)], color=SMALL, width=1.4)
        c.rounded_rect(5.85, y - 0.5, W - 0.1, y + 0.5, 0.12, fill=tint(col, 0.88), color=col, width=0.9)
        words(c, 6.1, y, name, pos="right")
        words(c, W - 0.35, y, gift, pos="left")


@figure("m2-13-three-views-strontium-titanate", size=(FULL, 2.45), kind="three-views",
        alt="Three panels. Left: a clear cut stone from the side, with a flat top and flat faces that run to a point below. Middle: eight octahedra of oxygen at the corners of a cube with a large strontium ion in the room between them. Right: the formula SrTiO3, the edge 390.53 picometres and the places of strontium, titanium and oxygen.")
def views(c):
    page(c, FULL, 2.45)
    x = panels(c, (0.05, 4.2, 8.8, W - 0.05), 0.1, 5.55, ("what the eye sees", "where the ions are", "what we write"))
    m, y = x[0], 3.55
    table = [(m - 0.8, y + 0.62), (m + 0.8, y + 0.62)]
    girdle = [(m + u, y) for u in (-1.5, -0.9, -0.3, 0.3, 0.9, 1.5)]
    tip = (m, y - 1.7)
    c.polygon([table[0], table[1], girdle[-1], tip, girdle[0]], fill="#EAF6FB", color=NIGHT, width=1.2)
    for a, b, col in (((girdle[0], girdle[1], tip), 0, "#CFE8F3"), ((girdle[2], girdle[3], tip), 0, "#B5DCEC"), ((girdle[4], girdle[5], tip), 0, "#DDF0F7"),
                      ((table[0], girdle[1], girdle[2]), 0, "#CFE8F3"), ((table[1], girdle[3], girdle[4]), 0, "#B5DCEC")):
        c.polygon(list(a), fill=col, color=GREY, width=0.6)
    c.segment(girdle[0], girdle[-1], color=NIGHT, width=0.9)
    c.path([table[0], girdle[2], (m, y + 0.62), girdle[3], table[1]], color=GREY, width=0.6)
    words(c, m, 1.05, "clear and hard", GREY)
    s = Solid(c, (x[1], 2.85), 1.72, 20, 14)
    octas(s, (0, 1), (0, 1), (0, 1), opacity=0.5)
    big(s, (0.5, 0.5, 0.5), 0.22, "Sr", up=4)
    s.paint()
    c.label((x[2], 4.85), r"\mathrm{SrTiO_3}", pos="center", size="large")
    c.label((x[2], 3.95), r"a = 390.53\ \mathrm{pm}", pos="center")
    lines(c, x[2], 2.5, (r"Ti: $0,\,0,\,0$", r"Sr: $\frac12,\,\frac12,\,\frac12$", r"O: $\frac12,\,0,\,0$ and"), leading=0.62)
    words(c, x[2], 0.95, r"$0,\,\frac12,\,0$ and $0,\,0,\,\frac12$")
