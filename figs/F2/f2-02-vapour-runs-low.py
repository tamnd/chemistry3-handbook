"""F2, Chapter 2, fig:lbl-vapour-runs-low. Vapour that is denser than air runs from an open bottle over the bench to a flame on the floor."""

from _f2_label import GLASS, LIQUID, STEEL, bottle, flame, number, tint

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-02-vapour-runs-low", size=(FULL, 2.7), kind="drawing",
        alt="A bench on the left with an open bottle. A blue layer runs from the mouth of the bottle down its side, along the bench, over the edge, and along the "
            "floor to a burner with a flame on the right. Mark 1 at the mouth, mark 2 at the edge, mark 3 at the flame.")
def runs_low(c):
    c.view(0, 13.4, 0, 6.8)
    c.segment((0.1, 0.4), (13.3, 0.4), width=1.4)
    c.path([(0.3, 3.0), (5.2, 3.0), (5.2, 3.22), (0.3, 3.22)], closed=True, fill=tint("#8A5A2B", 0.5), width=0.8)
    for x in (0.7, 4.7):
        c.path([(x, 0.4), (x + 0.2, 0.4), (x + 0.2, 3.0), (x, 3.0)], closed=True, fill=tint("#8A5A2B", 0.6), width=0.7)
    cloud = [(1.75, 5.35), (2.05, 5.62), (2.5, 5.5), (2.75, 5.0), (2.95, 4.0), (3.6, 3.62), (5.0, 3.55), (5.62, 3.2), (5.8, 2.0), (6.3, 1.25), (8.0, 1.02), (10.0, 0.98),
             (11.0, 0.95), (11.05, 0.45), (8.0, 0.44), (5.6, 0.44), (5.35, 1.4), (5.3, 3.0), (5.2, 3.26), (3.0, 3.26), (2.7, 3.3), (2.45, 4.6), (2.1, 5.2)]
    c.path(cloud, closed=True, smooth=True, fill=tint(LIQUID, 0.68), color=None)
    bottle(c, 1.75, 3.22, 1.35, 2.1, neck=0.42, cap=0.0, colour=GLASS)
    c.path([(1.13, 3.28), (2.37, 3.28), (2.37, 4.1), (1.13, 4.1)], closed=True, fill=tint(LIQUID, 0.4), color=None)
    c.rounded_rect(11.0, 0.4, 12.2, 0.62, 0.05, fill=tint(STEEL, 0.4), color=STEEL, width=0.8)
    c.rounded_rect(11.43, 0.6, 11.77, 1.7, 0.03, fill=tint(STEEL, 0.5), color=STEEL, width=0.8)
    flame(c, 11.6, 1.72, 1.2)
    c.arrow((3.3, 3.95), (4.6, 3.85), color=LIQUID, width=1.4)
    c.arrow((6.15, 2.9), (6.25, 1.75), color=LIQUID, width=1.4)
    c.arrow((7.4, 1.4), (9.6, 1.3), color=LIQUID, width=1.4)
    for p, n in (((1.2, 5.85), 1), ((6.0, 3.6), 2), ((7.95, 2.88), 3)):
        number(c, p, n)
    for x, y, words in ((1.55, 5.85, "vapour leaves the bottle"), (6.35, 3.6, "it falls over the edge"), (8.3, 3.1, "it reaches a flame, and"), (8.3, 2.65, "the fire runs back")):
        c.text((x, y), words, pos="right", gap=0)
