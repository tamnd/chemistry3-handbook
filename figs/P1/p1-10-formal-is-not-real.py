"""P1, Chapter 10, fig:lew-formal-is-not-real. The dipole that whole charges would give CO, and the measured one."""

from _p1_10 import CO, MARK, draw

from chb.figlib import FULL, figure

D, E100 = 112.8, 4.80320                       # pm (CCCBDB); debye for one charge at 100 pm
WHOLE, REAL = E100 * D / 100, 0.112            # refs/nelson1967
assert round(WHOLE, 2) == 5.42 and round(100 * REAL / WHOLE) == 2


@figure("p1-10-formal-is-not-real", size=(FULL, 1.5), kind="graph",
        alt="Left: carbon monoxide with a triple bond, one lone pair on each atom, minus on C and plus on O. Right: two bars. "
            "One whole charge on each atom would give 5.42 debye. Measured are 0.112 debye, a bar that is almost too short "
            "to see.")
def formal_is_not_real(c):
    c.fixed = 1.0
    draw(c, CO, (0.5, 0.0), bond=1.05, angles={0: [180, 125], 1: [0, 55]})
    k = 1.0
    for y, v, w, fill in ((0.45, WHOLE, "with whole charges", "white"), (-0.45, REAL, "measured", MARK)):
        c.polygon([(6.0, y - 0.2), (6.0 + k * v, y - 0.2), (6.0 + k * v, y + 0.2), (6.0, y + 0.2)], width=0.9, fill=fill)
        c.text((5.85, y), w, pos="left", gap=0)
        c.text((6.0 + k * v, y), f"{v:.2f} D" if v > 1 else "0.112 D", pos="right", gap=3)
    c.segment((6.0, -0.85), (6.0, 0.85), width=1.0)
