"""I2, Chapter 8, fig:mlo-donor. A ligand with a full cloud beside the bond pushes the lower shelf up."""

from _i2_08 import AIMS, BETWEEN, KINDS, flight, page, span, tie
from chb.figlib import FULL, figure


@figure("i2-08-donor-lifts-the-lower-shelf", size=(FULL, 2.6), aspect="auto", kind="energy-profile",
        alt="Left, bonds along the line only: t2g below and e g star above, with a wide gap. Right, the full p levels of fluoride, lower than t2g. In the middle the result: a lower level near fluoride, full, and t2g pushed up. "
            "The gap to e g star is smaller. e g star has not moved.")
def donor_lifts_the_lower_shelf(c):
    page(c, FULL, 2.6)
    top, t, p = 5.4, 3.1, 1.75
    for x, low, words in ((2.2, t, "without"), (6.9, t + 0.75, "with fluoride")):
        _, b = flight(c, x, top, 2, AIMS)
        c.label((b + 0.12, top), r"\mathrm{e_g^*}", pos="right", gap=0, color=AIMS)
        _, b = flight(c, x, low, 3, BETWEEN, ["u"] * 3)
        c.label((b + 0.12, low), r"\mathrm{t_{2g}}", pos="right", gap=0, color=BETWEEN)
        span(c, x - 1.05, low, top, r"\Delta_\mathrm{o}", side="left")
        c.text((x, 0.35), r"\strut " + words, gap=0)
    flight(c, 6.9, p - 0.55, 3, KINDS["donor"], ["ud"] * 3)
    flight(c, 11.6, p, 3, KINDS["donor"], ["ud"] * 3)
    tie(c, (3.65, t), (6.05, t + 0.75), hue=BETWEEN)
    tie(c, (7.75, p - 0.55), (10.75, p), hue=KINDS["donor"])
    tie(c, (8.35, t + 0.75), (10.75, p), hue=KINDS["donor"])
    c.text((11.6, p + 0.75), r"\strut full, beside the bond", gap=0, color=KINDS["donor"])
    c.text((11.6, 0.35), r"\strut $\mathrm{F^-}$", gap=0)
    c.text((6.9, t + 0.3), r"\strut pushed up", gap=0, color=BETWEEN)
