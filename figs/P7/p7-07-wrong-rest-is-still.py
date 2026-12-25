"""P7, Chapter 7, fig:btv-wrong-rest-is-still. Two pictures of a border at rest, one of them wrong."""

from _p7 import OXIDIZED, REDUCED, STRUT, liquid, meter, page
from _p7_07 import crystal, silver_ion

from chb.figlib import FULL, figure

COLOURS = "real"
R = 0.26


@figure("p7-07-wrong-rest-is-still", size=(FULL, 2.9), kind="particles",
        alt="Two pictures of a silver strip in water with silver ions, each with a meter that shows zero. Left, marked as wrong: the ions stand in the "
            "water and nothing is on its way. Right: three ions go to the metal and three leave it.")
def still(c):
    page(c, FULL, 2.9)
    for k, words in enumerate(("wrong: nothing crosses", "right: two equal crowds")):
        x0 = 0.4 + 6.9 * k
        liquid(c, x0 + 1.6, 1.0, x0 + 5.8, 4.9)
        crystal(c, x0 + 0.3, 1.35, 3, 7, R)
        c.path([(x0 + 0.82, 4.75), (x0 + 0.82, 5.9), (x0 + 1.6, 5.9)], width=1.0)
        meter(c, x0 + 2.05, 5.9, 0.42, "0")
        c.text((x0 + 3.0, 0.45), STRUT + r"\textbf{" + words + "}", pos="center")
        for m in range(6):
            y = 1.35 + 2 * R * m
            silver_ion(c, x0 + 4.6, y, R)
            if k and m % 2:
                c.arrow((x0 + 4.2, y), (x0 + 1.75, y), color=REDUCED, width=1.1, dash="dashed")
            elif k:
                c.arrow((x0 + 1.75, y), (x0 + 4.2, y), color=OXIDIZED, width=1.1)
        if not k:
            c.segment((x0 + 0.1, 1.1), (x0 + 5.7, 4.85), color="muted", width=1.6)
            c.segment((x0 + 0.1, 4.85), (x0 + 5.7, 1.1), color="muted", width=1.6)
