"""P2, Chapter 12, fig:cor-aluminium-cell. Where aluminium is made: hot salt between carbon and metal."""

from _p2_12_metal import BATH, CARBON
from _p2_12_push import ELECTRON, electron

from chb.figlib import BACK, FULL, figure, tint

METAL = "#C7CCD2"


def box(c, x0, y0, x1, y1, fill, **kw):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, fill=fill, layer=BACK, **kw)


@figure("p2-12-aluminium-cell", size=(FULL, 3.2), kind="apparatus",
        alt="A cut through a cell for aluminium. A steel box is lined with carbon. At the bottom lies melted aluminium, "
            "above it the hot bath of melted salt. Two blocks of carbon hang into the bath, and bubbles of carbon dioxide "
            "leave under them. A crust with alumina covers the bath. Electrons come in through a steel bar below and "
            "leave through the rods above.")
def cell(c):
    box(c, 0, 0, 9, 4.0, tint("#6E7680", 0.75), width=1.2)
    box(c, 0.25, 0.25, 8.75, 4.0, tint(CARBON, 0.45), color=None)
    box(c, 0.95, 1.05, 8.05, 4.0, tint(BATH, 0.45), color=None)
    box(c, 0.95, 1.05, 8.05, 1.85, METAL, width=0.6)
    box(c, 0.95, 3.45, 8.05, 3.8, "#F3F1EA", width=0.6)
    box(c, 0.95, 3.8, 8.05, 4.05, "white", color=None)
    box(c, -0.7, 0.48, 9.7, 0.72, "#8A9097", width=0.5)
    for x in (1.7, 5.0):
        box(c, x, 2.4, x + 2.3, 4.45, CARBON, width=0.6)
        box(c, x + 1.0, 4.45, x + 1.3, 5.4, "#8A9097", width=0.6)
        for i, (dx, r) in enumerate(((0.35, 0.08), (0.8, 0.1), (1.25, 0.07), (1.7, 0.11), (2.1, 0.08))):
            c.circle((x + dx, 2.26 - 0.02 * (i % 2)), r, n=14, width=0.6, fill="white")
        for y, r in ((2.6, 0.08), (3.0, 0.11)):
            c.circle((x + 2.47, y), r, n=14, width=0.6, fill="white")
    box(c, 0.6, 5.4, 8.6, 5.65, "#8A9097", width=0.6)
    electron(c, (-0.5, 0.6), 0.15)
    c.arrow((-1.3, 0.6), (-0.75, 0.6), color=ELECTRON, width=1.0)
    electron(c, (9.5, 0.6), 0.15)
    c.arrow((10.3, 0.6), (9.75, 0.6), color=ELECTRON, width=1.0)
    for x in (2.55, 5.85):
        electron(c, (x, 4.75), 0.15)
        c.arrow((x, 4.95), (x, 5.35), color=ELECTRON, width=1.0)
    c.text((4.5, 1.45), "melted aluminium", size="footnotesize")
    c.text((2.85, 3.0), "carbon", color="white", size="footnotesize")
    c.text((6.15, 3.0), "carbon", color="white", size="footnotesize")
    for y, yy, x, name in ((3.65, 4.6, 7.9, "crust and alumina"), (2.6, 3.0, 7.75, r"bath, 960\,$^\circ$C"),
                       (1.45, 1.9, 7.6, "cathode: the metal")):
        c.segment((x, y), (9.35, yy), width=0.5)
        c.text((9.45, yy), name, pos="right", gap=0, size="footnotesize")
    c.segment((1.75, 3.2), (-0.35, 3.6), width=0.5)
    c.text((-0.45, 3.6), "anode", pos="left", gap=0, size="footnotesize")
    c.segment((2.05, 2.2), (-0.35, 2.4), width=0.5)
    c.text((-0.45, 2.4), "carbon dioxide", pos="left", gap=0, size="footnotesize")
    c.segment((0.5, 1.4), (-0.35, 1.4), width=0.5)
    c.text((-0.45, 1.4), "lining of carbon", pos="left", gap=0, size="footnotesize")
