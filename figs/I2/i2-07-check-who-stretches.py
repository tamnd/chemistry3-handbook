"""I2, Chapter 7, fig:hmp-check-stretch. Four fillings to judge: which octahedron stretches."""

from _i2_07 import fill, page, panel, say, seats
from chb.figlib import FULL, figure


@figure("i2-07-check-who-stretches", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Four fillings on three low and two high places, called A to D, with 3, 4, 8 and 9 electrons, all with high spin.")
def check_who_stretches(c):
    page(c, FULL, 1.95)
    for k, n in enumerate((3, 4, 8, 9)):
        x0 = 0.1 + 3.35 * k
        panel(c, x0, 0.1, x0 + 3.2, 4.8)
        say(c, x0 + 0.35, 4.35, "ABCD"[k], pos="right", bold=True)
        seats(c, x0 + 1.6, 1.25, fill(n), w=0.72, gap=1.6)
        say(c, x0 + 1.6, 0.6, f"{n} electrons", small=True)
