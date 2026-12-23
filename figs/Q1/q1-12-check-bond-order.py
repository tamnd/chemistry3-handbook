"""Q1, Chapter 12, fig:huc-check-bond-order. The bond orders of a chain of six atoms."""

from _q1_12 import CARBON, atoms, chain, cloud, page, put, sticks, zigzag

from chb.figlib import figure

ORDERS = (0.871, 0.483, 0.785, 0.483, 0.871)


@figure("q1-12-check-bond-order", size=(4.8, 1.25), kind="structure",
        alt="A zigzag chain of six atoms with a number at each of its five bonds: 0.871, 0.483, 0.785, 0.483 and 0.871. All lines are equally thick.")
def six(c):
    page(c, 4.8, 1.25)
    p = cloud(6, chain(6), 6)[5]
    assert tuple(round(v, 3) for v in p.values()) == ORDERS
    pts = put(zigzag(6), (6.1, 1.5), 2.1)
    sticks(c, pts, chain(6), width=1.8)
    atoms(c, pts, 0.13, CARBON)
    for i, v in enumerate(ORDERS):
        m = ((pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2)
        c.label(m, f"{v:.3f}", pos="above left" if i % 2 == 0 else "below left", gap=3, tick=True)
