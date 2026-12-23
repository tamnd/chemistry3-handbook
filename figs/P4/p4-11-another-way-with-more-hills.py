"""P4, Chapter 11, fig:hel-more-hills. The old way over one high hill and the new way over three low ones. Invented heights."""

from _p4_11 import FULL, NEW, OLD, hills, page

from chb.figlib import figure

XS = (1.6, 3.6, 4.7, 5.9, 7.0, 8.2, 10.4)
NEW_E = (0, 42, 14, 40, 6, 36, -28)


@figure("p4-11-another-way-with-more-hills", size=(FULL, 2.85), kind="energy-profile",
        alt="Energy along the way from A to B. A grey line goes over one high hill: the old way, still open. A green line goes from the same "
            "start to the same end over three low hills with two valleys: the new way. In the valleys A, and then B, sits on the helper C.")
def ways(c):
    page(c, FULL, 2.85)
    y = lambda e: 2.45 + 0.041 * e
    c.path([(0.6, 0.75), (12.3, 0.75)], arrow="->", width=0.9)
    c.path([(0.6, 0.75), (0.6, 6.75)], arrow="->", width=0.9)
    c.text((0.75, 6.75), "energy", pos="right", gap=3)
    c.text((6.4, 0.35), "from the start to the end", pos="center", color="muted")
    ox, oe = hills((0, 92, -28), (1.6, 5.95, 10.4))
    nx, ne = hills(NEW_E, XS)
    c.path([(0.9, y(0)), (1.6, y(0))], color="ink", width=2.0)
    c.path([(10.4, y(-28)), (11.4, y(-28))], color="ink", width=2.0)
    c.path(list(zip(ox, y(oe), strict=True)), color=OLD, width=1.8)
    c.path(list(zip(nx, y(ne), strict=True)), color=NEW, width=2.2)
    c.label((1.2, y(0) - 0.12), "\\mathrm{A}", pos="below", gap=2)
    c.label((10.9, y(-28) + 0.05), "\\mathrm{B}", pos="above", gap=2)
    c.text((7.0, 5.95), "the old way: one high hill, still open", pos="right", gap=0, color=OLD)
    c.text((9.0, 3.95), "the new way:", pos="right", gap=0, color=NEW)
    c.text((9.0, 3.5), "three low hills", pos="right", gap=0, color=NEW)
    c.label((XS[2], y(14) - 0.1), "\\mathrm{CA}", pos="below", gap=2, color=NEW)
    c.label((XS[4], y(6) - 0.1), "\\mathrm{CB}", pos="below", gap=2, color=NEW)
