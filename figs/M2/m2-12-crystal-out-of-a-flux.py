"""A crystal grows in a liquid from all sides, and sits in a block when all is cold."""

from _m2_making import *


@figure("m2-12-crystal-out-of-a-flux", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Left: a cup with a liquid. In its middle a clear crystal with flat faces, and arrows with small balls come to it from all sides. Right: the same cup when it is cold. The liquid is now a hard block with a crooked pattern, and the crystal is caught in it.")
def flux(c):
    page(c, FULL, 2.3)
    for x, t, ink, fill in ((0.8, "hot: the flux is a liquid", AMBER, 0.86), (7.7, "cold: the flux is a block", GREY, 0.80)):
        c.polygon([(x, 0.95), (x + 5.0, 0.95), (x + 5.0, 4.4), (x, 4.4)], fill=tint(ink, fill), color=tint(ink, fill), width=0.4)
        c.path([(x, 5.0), (x, 0.9), (x + 5.0, 0.9), (x + 5.0, 5.0)], color=EDGE, width=2.2)
        words(c, x + 2.5, 0.42, t, colour="mutedtext")
    rnd = random.Random(2)
    for _ in range(46):
        x, y, a = rnd.uniform(7.95, 12.2), rnd.uniform(1.15, 4.15), rnd.uniform(0, math.pi)
        p, q = (x, y), (x + 0.4 * math.cos(a), min(max(y + 0.4 * math.sin(a), 1.0), 4.3))
        if min(math.dist(p, (10.2, 2.65)), math.dist(q, (10.2, 2.65))) > 1.15:
            c.segment(p, q, color=tint(GREY, 0.35), width=1.0)
    for x in (3.3, 10.2):
        octahedron(c, x, 2.65, 1.0, ROSE)
    for k in range(8):
        a = math.pi * (k / 4 + 0.125)
        far, near = 2.05, 1.32
        p = 3.3 + far * math.cos(a), 2.65 + 0.72 * far * math.sin(a)
        c.circle(p, 0.09, fill=ROSE, color=ROSE, width=0.5)
        c.arrow((3.3 + 0.94 * far * math.cos(a), 2.65 + 0.94 * 0.72 * far * math.sin(a)), (3.3 + near * math.cos(a), 2.65 + 0.8 * near * math.sin(a)), color=ROSE, width=1.2)
    c.arrow((6.1, 2.65), (7.4, 2.65), color="ink", width=1.6)
