"""T1, Chapter 9, Section 3. The way of the water out of a chimney: vapour, drops, vapour again."""

from _t1_09 import BACK, FULL, GREY, METAL, WATER, cloud, figure, math, page, rect, tint, words

from chb.figlib import particles as pt

H = 2.55
def bend(c, p, q, r):
    """A dotted bend from p to r that leans to q: the edge of moist air that nobody sees."""
    way = [((1 - u) ** 2 * p[0] + 2 * u * (1 - u) * q[0] + u * u * r[0], (1 - u) ** 2 * p[1] + 2 * u * (1 - u) * q[1] + u * u * r[1]) for u in (i / 20 for i in range(21))]
    c.path(way, color=GREY, width=0.7, dash="dotted")


@figure("t1-09-cloud-is-not-smoke", size=(FULL, H), kind="drawing",
        alt="A chimney on the left and a plume that goes to the right in the wind. Close to the mouth there is a gap with nothing to see: vapour. Then comes a white cloud made of drops. At its far end the cloud becomes thin and ends: the drops have evaporated, and it is vapour again. Three small circles show single water molecules, a crowd of them in a drop, and single molecules again.")
def way(c):
    page(c, FULL, H)
    rect(c, 0.1, 0.1, 13.36, 6.38, colour=None, fill=tint(WATER, 0.86), layer=BACK)
    rect(c, 0.5, 0.1, 1.5, 2.55, fill=tint(METAL, 0.3))
    cloud(c, 4.4, 3.2, ((0, 0, 0.42), (0.55, 0.25, 0.6), (1.35, 0.35, 0.75), (2.3, 0.45, 0.8), (3.2, 0.55, 0.72), (4.0, 0.65, 0.5), (4.55, 0.7, 0.3)), share=0.97)
    for ends in (((0.55, 2.6), (1.6, 3.7), (4.0, 3.65)), ((1.45, 2.6), (2.2, 2.9), (4.0, 2.85)), ((9.15, 4.25), (10.5, 4.65), (12.9, 4.8)), ((9.1, 3.55), (10.5, 3.4), (12.9, 3.3))):
        bend(c, *ends)
    for x, y, kind in ((2.45, 1.2, "gas"), (6.7, 1.2, "drop"), (11.3, 1.2, "gas")):
        c.circle((x, y), 0.85, width=1.0, fill="white")
        if kind == "gas":
            for dx, dy, turn in ((-0.42, 0.3, 20), (0.35, 0.38, 130), (0.05, -0.42, 260)):
                pt.molecule(c, (x + dx, y + dy), "H2O", r=0.15, turn=turn)
        else:
            for k in range(8):
                a = 2 * math.pi * k / 7
                q = (0, 0) if k == 7 else (0.5 * math.cos(a), 0.5 * math.sin(a))
                pt.molecule(c, (x + q[0], y + q[1]), "H2O", r=0.15, turn=57 * k)
    words(c, 2.5, 5.6, ["vapour:", "nothing to see"], colour=WATER)
    words(c, 6.6, 5.6, ["cold air came in:", "drops, a white cloud"])
    words(c, 11.3, 5.6, ["more dry air:", "vapour again"], colour=WATER)
    c.segment((2.5, 2.05), (2.6, 3.05), color=GREY, width=0.7)
    c.segment((6.7, 2.05), (6.7, 2.85), color=GREY, width=0.7)
    c.segment((11.3, 2.05), (11.2, 3.7), color=GREY, width=0.7)
