"""I2, Chapter 6, fig:spn-three-drawings. Three drawings of the five electrons of iron(III) in water."""

from _i2_06 import page, panel, say, seats
from chb.figlib import FULL, figure


@figure("i2-06-problem-three-drawings", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Three drawings of five electrons on three low and two high places. A: one in each place, all arrows up. B: one in each place, two of the arrows down. C: two pairs and a single electron below, nothing above.")
def problem_three_drawings(c):
    page(c, FULL, 1.75)
    for k, held in enumerate(((["u", "u", "u"], ["u", "u"]), (["u", "d", "u"], ["d", "u"]), (["ud", "ud", "u"], ["", ""]))):
        x0 = 0.1 + 4.5 * k
        panel(c, x0, 0.1, x0 + 4.25, 4.3)
        say(c, x0 + 0.35, 3.85, "ABC"[k], bold=True, pos="right")
        seats(c, x0 + 2.12, 0.7, held, w=0.8, gap=1.5)
