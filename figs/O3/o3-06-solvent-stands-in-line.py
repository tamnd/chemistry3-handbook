"""O3, Chapter 6: solvent stands in line."""

from _o3_06 import GREY, IN, OUT, WATER, ball, dots, frame, math, page, water, words

from chb.figlib import FULL, figure


@figure("o3-06-solvent-stands-in-line", size=(FULL, 2.6), aspect="auto", kind="particles",
        alt="Two pictures with water molecules. Left: a molecule R-Cl, and the water molecules around it point in all directions. Right: R with a growing plus and Cl with a growing minus, further apart. The water "
            "molecules beside R turn their oxygen to it, and those beside Cl turn a hydrogen atom to it.")
def solvent_stands_in_line(c):
    page(c, FULL, 2.6)
    frame(c, 0.15, 0.75, 6.65, 6.4, WATER, 0.96)
    frame(c, 6.95, 0.75, 13.45, 6.4, WATER, 0.96)
    words(c, 3.4, 0.35, "before: the water turns freely")
    words(c, 10.2, 0.35, "on the pass: the water stands in line")
    c.segment((3.0, 3.6), (3.9, 3.6), color="ink", width=2.0)
    ball(c, 2.85, 3.6, GREY, "R", 0.52, 0.7)
    ball(c, 4.0, 3.6, OUT, "Cl", 0.46, 0.7)
    spots = [(0.9, 5.6, 200), (2.2, 5.3, 40), (3.5, 5.75, 300), (4.8, 5.2, 120), (6.0, 5.7, 10), (0.9, 3.9, 90), (5.6, 3.9, 250), (1.0, 2.2, 330), (2.3, 1.75, 160), (3.6, 2.2, 60), (4.9, 1.6, 20), (6.0, 2.4, 190)]
    for x, y, a in spots:
        water(c, x, y, a)
    p, q = (9.0, 3.6), (11.4, 3.6)
    dots(c, (9.55, 3.6), (10.9, 3.6), "ink", 6, 0.035)
    ball(c, *p, IN, "R", 0.52, 0.8)
    ball(c, *q, OUT, "Cl", 0.46, 0.7)
    words(c, 9.62, 4.2, "$\\delta+$", IN)
    words(c, 10.75, 4.2, "$\\delta-$", OUT)
    for d in (75, 125, 180, 235, 285):
        a = math.radians(d)
        water(c, p[0] + 1.15 * math.cos(a), p[1] + 1.15 * math.sin(a), d)
    for d in (-105, -55, 0, 55, 105):
        a = math.radians(d)
        water(c, q[0] + 1.15 * math.cos(a), q[1] + 1.15 * math.sin(a), d + 180 + 52)
