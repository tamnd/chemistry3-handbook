"""M2, Chapter 7, fig:rtb-lab-circle. The paper lab: a polygon in a circle, a ruler, and the strip that collects all levels."""

from _m2_bands import BAND, FULL, FULLC, figure, math, page, ring, say, tint


@figure("m2-07-lab-levels-on-a-circle", size=(FULL, 3.0), kind="drawing",
        alt="Left, a circle with an octagon that stands on a corner, and a ruler beside it with zero at the height of the centre and marks for 5 centimetres up and down. Dashed lines go from the "
            "corners to the ruler. Right, a strip of paper with six columns for 3, 4, 6, 8, 12 and 24 corners; the columns for 6 and 8 have their levels drawn, the others are empty.")
def lab(c):
    page(c, FULL, 3.0)
    x, y, r = 2.9, 3.9, 2.4
    c.circle((x, y), r, color="muted", width=1.0)
    pts = [(x + r * math.sin(2 * math.pi * j / 8), y - r * math.cos(2 * math.pi * j / 8)) for j in range(8)]
    c.polygon(pts, color=BAND, width=1.4)
    c.polygon([(5.8, y - 2.7), (6.7, y - 2.7), (6.7, y + 2.7), (5.8, y + 2.7)], color="ink", width=0.8, fill=tint("#B45309", 0.85))
    for i in range(-5, 6):
        c.segment((5.8, y + i * r / 5), (6.05, y + i * r / 5), color="ink", width=0.8)
        if i in (-5, 0, 5):
            c.text((6.1, y + i * r / 5), str(i).replace("-", "\N{MINUS SIGN}"), pos="right", gap=1, size="footnotesize")
    for p in pts:
        c.circle(p, 0.08, color=None, fill=BAND)
        c.segment(p, (5.8, p[1]), color="muted", width=0.6, dash="dashed")
    say(c, 2.9, 0.65, "a circle with a radius of 5 cm")
    say(c, 6.2, 0.65, "ruler")
    for i, n in enumerate((3, 4, 6, 8, 12, 24)):
        a = 7.7 + 0.88 * i
        c.polygon([(a, y - 2.7), (a + 0.88, y - 2.7), (a + 0.88, y + 2.7), (a, y + 2.7)], color="muted", width=0.7)
        say(c, a + 0.44, y + 3.0, str(n))
        if n in (6, 8):
            for v in sorted({round(u, 6) for u in ring(n)}):
                c.segment((a + 0.14, y + v * r / 2), (a + 0.74, y + v * r / 2), color=FULLC, width=1.8)
    say(c, 10.35, 0.65, "the strip, one column for each polygon")
