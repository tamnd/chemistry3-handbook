"""I2, Chapter 5, fig:hue-mix. The gap of nickel(II) with water and ammonia together, as the mean of the six ligands."""

from _i2_05 import digits, page
from _i2_complex import small
from _i2_numbers import GAP
from chb.figlib import FULL, figure


@figure("i2-05-mix-of-ligands", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="A straight line for the gap of nickel(II) against the number of ammonia, from 0 to 6. It goes from 8500 per centimetre for six water to 10,750 for six ammonia. The two ends are full "
            "points, measured. The five points between are open, a guess. Below stand small drawings of the complexes with 0, 2, 4 and 6 ammonia.")
def mix_of_ligands(c):
    page(c, FULL, 2.8)
    a, b = GAP["[Ni(H2O)6]2+"][0], GAP["[Ni(NH3)6]2+"][0]
    x, y = lambda n: 2.0 + 1.6 * n, lambda v: 2.75 + 3.4 * (v - 8000) / 3000
    c.segment((1.3, 2.75), (12.4, 2.75), width=1.0)
    c.segment((1.3, 2.75), (1.3, 6.5), width=1.0)
    for v in (8000, 9000, 10000, 11000):
        c.segment((1.2, y(v)), (1.3, y(v)), width=0.9)
        c.text((1.1, y(v)), r"\strut " + digits(v), pos="left", gap=0)
    c.text((1.5, 6.6), r"\strut gap in cm$^{-1}$", pos="right", gap=0, color="muted")
    c.segment((x(0), y(a)), (x(6), y(b)), color="muted", width=1.0, dash="dashed")
    for n in range(7):
        v = a + (b - a) * n / 6
        c.circle((x(n), y(v)), 0.11, fill="ink" if n in (0, 6) else "white", color="ink", width=1.2)
        if n in (0, 3, 6):
            c.text((x(n) + 0.2, y(v) - 0.35), r"\strut " + digits(v), pos="right", gap=0)
        c.text((x(n), 2.4), r"\strut " + str(n), gap=0)
        if n % 2 == 0:
            order = (0, 1, 3, 5, 2, 4)
            who = ["H2O"] * 6
            for k in order[:n]:
                who[k] = "NH3"
            small(c, x(n), 1.35, who, 0.62, 0.19, 0.16)
    c.text((x(3), 0.25), r"\strut number of $\mathrm{NH_3}$ among the six ligands (blue)", gap=0, color="muted")
