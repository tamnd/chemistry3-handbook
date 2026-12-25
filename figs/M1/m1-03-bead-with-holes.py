"""M1, Chapter 3, fig:avg-bead. One bead of the gel, cut open, with small coils in its holes and a large coil that fits into none."""

from _m1_03 import FULL, GEL, GREY, LIQUID, MASS, NUM, bold, coil, figure, page, rect, say

HOLES = [(3.55, 5.3, 0.42), (4.75, 4.2, 0.5), (3.95, 2.65, 0.38), (5.35, 2.35, 0.48), (4.2, 3.5, 0.3), (6.3, 3.35, 0.4), (5.6, 5.0, 0.34), (3.2, 3.85, 0.36), (6.35, 4.45, 0.3), (4.75, 1.55, 0.3)]
WAYS = [((3.0, 6.3), (3.55, 5.3), 0.3), ((3.55, 5.3), (4.75, 4.2), 0.2), ((4.75, 4.2), (4.2, 3.5), 0.18), ((4.2, 3.5), (3.95, 2.65), 0.16), ((3.95, 2.65), (3.0, 1.55), 0.26), ((7.6, 3.2), (6.3, 3.35), 0.3),
        ((6.3, 3.35), (5.35, 2.35), 0.2), ((5.35, 2.35), (5.8, 0.75), 0.3), ((5.6, 5.0), (6.0, 6.3), 0.24), ((2.0, 3.95), (3.2, 3.85), 0.26), ((3.2, 3.85), (4.2, 3.5), 0.15), ((7.6, 4.75), (6.35, 4.45), 0.2),
        ((5.35, 2.35), (4.75, 1.55), 0.16), ((4.75, 4.2), (5.6, 5.0), 0.18)]


@figure("m1-03-bead-with-holes", size=(FULL, 2.75), aspect="auto", kind="particles",
        alt="A round bead of gel, cut open. It is full of holes that are joined by narrow ways and open to the outside. Small blue coils sit in several holes and drift outside. Two large orange coils are wider than every hole and stay outside, where an "
            "arrow shows the stream.")
def bead(c):
    page(c, FULL, 2.75)
    rect(c, 0.1, 0.1, 9.35, 6.85, None, LIQUID, 0)
    c.circle((4.8, 3.5), 2.6, n=90, color="#9A7B3F", fill=GEL, width=1.4)
    for a, b, w in WAYS:
        dx, dy = b[0] - a[0], b[1] - a[1]
        d = (dx * dx + dy * dy) ** 0.5
        u, v = -dy / d * w / 2, dx / d * w / 2
        c.polygon([(a[0] + u, a[1] + v), (b[0] + u, b[1] + v), (b[0] - u, b[1] - v), (a[0] - u, a[1] - v)], fill=LIQUID, color=None, width=0)
    for x, y, r in HOLES:
        c.circle((x, y), r, n=40, color=None, fill=LIQUID, width=0)
    for k, (x, y) in enumerate(((3.55, 5.3), (4.75, 4.2), (5.4, 2.35), (3.2, 3.85), (6.3, 3.35), (3.95, 2.65), (1.5, 2.55), (8.3, 5.3), (7.75, 1.2))):
        coil(c, x, y, 0.23, 30 + k, NUM, 1.3)
    coil(c, 1.3, 5.2, 0.75, 3, MASS, 1.6)
    coil(c, 8.4, 3.0, 0.75, 5, MASS, 1.6)
    c.arrow((0.55, 3.9), (0.55, 0.9), color=GREY, width=1.8)
    say(c, 0.8, 1.0, "the stream", pos="right", color=GREY)
    say(c, 9.6, 6.1, bold("large coil"), pos="right", color=MASS)
    say(c, 9.6, 5.65, ["fits into no hole", "and stays in the", "stream"], pos="right")
    say(c, 9.6, 3.9, bold("small coil"), pos="right", color=NUM)
    say(c, 9.6, 3.45, ["wanders in, rests,", "and wanders out"], pos="right")
    say(c, 9.6, 2.1, bold("bead"), pos="right", color="#7A5E2A")
    say(c, 9.6, 1.65, ["a net of long", "chains, swollen", "with solvent"], pos="right")
