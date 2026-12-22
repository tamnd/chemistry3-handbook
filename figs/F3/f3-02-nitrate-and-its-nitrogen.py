"""F3, Chapter 2, fig:usi-nitrate-and-its-nitrogen. A nitrate ion and the part of its mass that is nitrogen."""

from math import cos, pi, sin

from _f3_02 import COUNT, MOLAR, tint

from chb.figlib import WIDE, figure

SHARE = MOLAR["N"] / MOLAR["NO3"]
assert f"{100 * SHARE:.1f}" == "22.6"


@figure("f3-02-nitrate-and-its-nitrogen", size=(WIDE, 1.5), kind="drawing",
        alt="A nitrate ion with one nitrogen atom in the middle and three oxygen atoms around it. Beside it a bar for its mass: 22.6 percent "
            "nitrogen, coloured, and 77.4 percent oxygen, grey.")
def nitrate_and_its_nitrogen(c):
    for a in (90, 210, 330):
        c.circle((1.15 * cos(a * pi / 180), 1.15 * sin(a * pi / 180)), 0.72, color="muted", width=0.8, fill="white")
        c.text((1.25 * cos(a * pi / 180), 1.25 * sin(a * pi / 180)), "O", pos="center", color="muted")
    c.circle((0, 0), 0.72, color=COUNT, width=1.0, fill=tint(COUNT, 0.65))
    c.text((0, 0), "N", pos="center", color=COUNT)
    x, w = 3.4, 10.0
    c.polygon([(x, -0.45), (x + w * SHARE, -0.45), (x + w * SHARE, 0.45), (x, 0.45)], color=COUNT, width=0.9, fill=tint(COUNT, 0.65))
    c.polygon([(x + w * SHARE, -0.45), (x + w, -0.45), (x + w, 0.45), (x + w * SHARE, 0.45)], color="muted", width=0.9, fill="white")
    c.text((x + w * SHARE / 2, 0), r"22.6\%", pos="center", color=COUNT)
    c.text((x + w * (1 + SHARE) / 2, 0), "three oxygen atoms", pos="center", color="muted")
    c.text((x, 0.9), "14.007 g", pos="right", gap=0, color=COUNT)
    c.text((x + w, -0.95), "62.004 g in one mole", pos="left", gap=0)
