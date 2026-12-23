"""A2, Chapter 10, fig:crs-over-the-wall. The strip of the measured HMBC map under the CH3 at 1.28 ppm."""

from _a2_10 import CARBON, CARBONS, FULL, GREY, HMBC, PROTON, STRUT, Axis, bend, carbon_side, figure, frame, lines, page


@figure("a2-10-hmbc-over-the-wall", size=(FULL, 3.4), aspect="auto", kind="spectrum",
        alt="Left a narrow strip of the measured HMBC map of linalool, around the proton shift 1.28 ppm. Three tall spots stand at the "
            "carbon lines F 42.0, E 73.5 and A 145.0. Right the part of the molecule around the C-OH: three dashed arrows go from the CH3 "
            "to E over two bonds and to A, the CH of the CH2=CH group, and to F over three bonds.")
def wall(c):
    page(c, FULL, 3.4)
    across, down = Axis([(1.42, 1.14, 1.4, 4.6)]), Axis([(14, 160, 7.5, 1.3)])
    frame(c, across, down, (1.4, 1.3, 1.2), (20, 40, 60, 80, 100, 120, 140, 160), "")
    lines(c, "1138-hmbc", across, down, (400, 1200, 3000), HMBC, 0.8)
    carbon_side(c, down, 1.32, {n: CARBONS[n] for n in "AEF"})
    c.text((across.at(1.28), 7.85), STRUT + "i, 1.28", color=PROTON)
    c.text((3.0, 0.3), STRUT + "proton across, carbon down, in ppm")
    for n, words in (("F", "three bonds"), ("E", "two bonds"), ("A", "three bonds")):
        y = down.at(CARBONS[n])
        c.segment((5.5, y), (5.95, y), color=GREY, width=0.6)
        c.text((6.05, y), STRUT + words, pos="right", gap=0)
    e, g, a, f, o = (10.5, 4.2), (12.5, 4.2), (10.5, 2.2), (8.6, 4.2), (10.5, 5.9)
    for q in (g, a, f, o):
        c.segment(e, q, color="ink", width=1.4)
    for q, w, words in ((e, 0.3, "C"), (g, 0.55, r"CH$_3$"), ((9.98, 2.2), 0.98, r"CH$_2$=CH"), (f, 0.55, r"CH$_2$"), (o, 0.45, "OH")):
        c.polygon([(q[0] - w, q[1] - 0.3), (q[0] + w, q[1] - 0.3), (q[0] + w, q[1] + 0.3), (q[0] - w, q[1] + 0.3)], color=None, fill="white")
        c.text(q, STRUT + words, size="large")
    for q, n, dx, dy in ((e, "E", -0.3, -0.5), (g, "G", 0.25, 0.55), (a, "A", 0.02, -0.55), (f, "F", -0.05, 0.55)):
        c.text((q[0] + dx, q[1] + dy), STRUT + n, color=CARBON)
    c.text((12.95, 3.65), STRUT + "i", color=PROTON)
    for q, up, short in ((a, 0.6, (0.42, 0.55)), (f, -0.75, (0.5, 0.45)), (e, 0.2, (0.6, 0.35))):
        c.path(bend(g, q, up, short), color=HMBC, width=1.6, dash="dashed", arrow="->")
