"""I2, Chapter 4, fig:cfs-two-up. The two shelves with their places about the mean."""

from _i2 import shelves
from _i2_04 import AIMS, BETWEEN, page

from chb.figlib import FULL, figure


@figure("i2-04-two-up-three-down", size=(FULL, 1.95), aspect="auto", kind="energy-profile",
        alt="Two shelves. Above, two lines named e g, at plus 0.6 of the gap. Below, three lines named t 2 g, at minus 0.4 of the gap. A broken line "
            "between them is the mean. A double arrow marks the gap, delta o.")
def two_up_three_down(c):
    page(c, FULL, 1.95)
    low, high = shelves(c, 4.6, 0.95, 3.0, middle=True, label=r"\Delta_\mathrm{o}")
    mean = low + 0.4 * (high - low)
    c.segment((5.75, mean), (8.3, mean), color="muted", width=0.8, dash="dashed")
    c.text((8.45, mean), r"\strut the mean of the five, 0", pos="right", gap=0, color="muted")
    c.text((8.45, high), r"\strut two at $+0.6\,\Delta_\mathrm{o}$", pos="right", gap=0, color=AIMS)
    c.text((8.45, low), r"\strut three at $-0.4\,\Delta_\mathrm{o}$", pos="right", gap=0, color=BETWEEN)
