"""F3, Chapter 6, fig:prp-two-moneys. The density of the water in the jug: first a difference in grams, then a quotient in percent."""

from math import hypot

from _f3_06 import EMPTY_JUG, FULL_JUG, MEAN, READ, SPREAD, U_STEP, U_VOLUME, VOLUME

from chb.figlib import FULL, figure, tint

WATER = FULL_JUG - EMPTY_JUG
U_WATER = hypot(U_STEP, U_STEP)
P_WATER, P_VOLUME = 100 * U_WATER / WATER, 100 * U_VOLUME / VOLUME
assert f"{WATER} {U_WATER:.2f} {P_WATER:.2f} {100 * 7.3 / 500:.2f} {hypot(0.08, 1.46):.2f} {0.0146 * WATER / VOLUME:.3f}" == "507 0.41 0.08 1.46 1.46 0.015"
assert abs(P_VOLUME - 1.46) < 0.01


@figure("f3-06-two-moneys", size=(FULL, 2.6), kind="graph",
        alt="A way in steps. Full jug, 649 plus or minus 0.29 grams, and empty jug, 142 plus or minus 0.29 grams, give the water, 507 plus or minus 0.41 "
            "grams. Then the money is changed: 0.08 percent. With the volume, 500 millilitres and 1.46 percent, this gives the density, 1.014 grams in a "
            "millilitre and 1.46 percent, which is 0.015.")
def two_moneys(c):
    def box(x, y, w, name, line, colour):
        c.polygon([(x, y - 0.62), (x + w, y - 0.62), (x + w, y + 0.62), (x, y + 0.62)], color=colour, width=0.9, fill=tint(colour, 0.85))
        c.text((x + w / 2, y + 0.27), name)
        c.text((x + w / 2, y - 0.27), line, color=colour)
    box(0, 3.0, 3.0, "full jug, 649 g", "± 0.29 g", READ)
    box(0, 1.2, 3.0, "empty jug, 142 g", "± 0.29 g", READ)
    box(4.6, 2.1, 2.7, "water, 507 g", "± 0.41 g", READ)
    box(8.6, 2.1, 3.0, "water, 507 g", r"± 0.08\%", MEAN)
    box(8.6, 0.3, 3.0, "volume, 500 mL", r"± 1.46\%", MEAN)
    box(13.0, 1.2, 4.3, r"$\rho$ = 1.014 g/mL", r"± 1.46\% = 0.015 g/mL", SPREAD)
    c.arrow((3.05, 3.0), (4.55, 2.35), width=1.0)
    c.arrow((3.05, 1.2), (4.55, 1.85), width=1.0)
    c.arrow((7.35, 2.1), (8.55, 2.1), width=1.0)
    c.arrow((11.65, 2.1), (12.95, 1.45), width=1.0)
    c.arrow((11.65, 0.3), (12.95, 0.95), width=1.0)
    c.text((5.95, 3.35), "a difference: in grams", color=READ)
    c.text((11.6, 3.35), "a quotient: in percent", color=MEAN)
    c.text((8.0, 1.2), "change", color="muted")
