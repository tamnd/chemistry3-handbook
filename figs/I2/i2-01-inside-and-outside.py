"""I2, Chapter 1, fig:wer-inside. The purple salt in water: one chloride inside, two outside."""

from _i2_01 import AMMONIA, INSIDE, OUTSIDE, ball, metal, page, tint
from _i2_complex import hashed, places, plain, wedge

from chb.figlib import FULL, figure

COLOURS = "real"
WATER = ((1.0, 5.4), (2.6, 6.2), (0.9, 2.4), (2.2, 0.9), (5.6, 0.55), (9.3, 6.3), (11.0, 5.5), (12.5, 6.1), (9.3, 1.1), (12.4, 0.9), (11.0, 2.3),
         (12.9, 2.75), (0.8, 4.0))


@figure("i2-01-inside-and-outside", size=(FULL, 2.75), aspect="auto", kind="particles",
        alt="In the middle, inside a dashed line, a cobalt with five ammonia and one chloride, blue, marked: inside, moves as one piece. Outside "
            "the line are two chloride ions, brown, and many water molecules, marked: outside, come and go. A silver ion beside one of the "
            "outer chlorides meets it.")
def inside_and_outside(c):
    page(c, FULL, 2.75)
    c.polygon([(0.05, 0.05), (13.41, 0.05), (13.41, 6.93), (0.05, 6.93)], fill="#EFF6FF", color=None, width=0)
    for x, y in WATER:
        for dx in (-0.17, 0.17):
            c.circle((x + dx, y - 0.13), 0.1, fill="white", color="#94A3B8", width=0.7)
        c.circle((x, y), 0.17, fill=tint("#C2410C", 0.72), color="#C2410C", width=0.7)
    o = (5.4, 3.45)
    c.circle(o, 2.15, fill="white", color=INSIDE, width=1.6, dash="dashed")
    at = places(*o, 1.4)
    for k in (4, 5, 0, 1, 2, 3):
        (hashed if k > 3 else plain if k < 2 else wedge)(c, o, at[k], 0.38, 0.4)
        ball(c, at[k], "Cl" if k == 0 else "NH3", INSIDE if k == 0 else AMMONIA, 0.4, charge="-" if k == 0 else "")
        if k == 1:
            metal(c, o, "Co", 0.38)
    for p in ((8.75, 4.9), (8.7, 2.35)):
        ball(c, p, "Cl", OUTSIDE, 0.38, charge="-")
    ball(c, (9.6, 4.9), "Ag", "#475569", 0.38, charge="+")
    c.text((10.15, 4.65), "silver finds it", pos="right", gap=0)
    c.text((2.95, 5.3), r"\textbf{inside:}", color=INSIDE, pos="left", gap=0)
    c.text((2.95, 4.85), "one piece", color=INSIDE, pos="left", gap=0)
    c.text((9.3, 3.45), r"\textbf{outside:} come and go", color=OUTSIDE, pos="right", gap=0)
