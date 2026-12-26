"""I2, Chapter 8, fig:mlo-acceptor. A ligand with an empty cloud beside the bond pulls the lower shelf down."""

from _i2_08 import AIMS, BETWEEN, KINDS, flight, page, span, tie
from chb.figlib import FULL, figure


@figure("i2-08-acceptor-lowers-it", size=(FULL, 2.75), aspect="auto", kind="energy-profile",
        alt="Left, bonds along the line only: t2g below and e g star above. Right, the empty pi star levels of carbon monoxide, higher than t2g. In the middle the result: t2g is pushed down and holds the electrons of the metal, and an "
            "empty level goes up. The gap to e g star is larger.")
def acceptor_lowers_it(c):
    page(c, FULL, 2.75)
    top, t, p = 4.75, 2.75, 5.35
    for x, low, words in ((2.2, t, "without"), (6.9, t - 0.95, "with carbon monoxide")):
        _, b = flight(c, x, top, 2, AIMS)
        c.label((b + 0.12, top), r"\mathrm{e_g^*}", pos="right", gap=0, color=AIMS)
        _, b = flight(c, x, low, 3, BETWEEN, ["ud"] * 3)
        c.label((b + 0.12, low), r"\mathrm{t_{2g}}", pos="right", gap=0, color=BETWEEN)
        span(c, x - 1.05, low, top, r"\Delta_\mathrm{o}", side="left")
        c.text((x, 0.35), r"\strut " + words, gap=0)
    flight(c, 6.9, p + 0.75, 3, KINDS["acceptor"])
    flight(c, 11.6, p, 3, KINDS["acceptor"])
    tie(c, (3.65, t), (6.05, t - 0.95), hue=BETWEEN)
    tie(c, (7.75, p + 0.75), (10.75, p), hue=KINDS["acceptor"])
    tie(c, (8.35, t - 0.95), (10.75, p), hue=KINDS["acceptor"])
    c.label((11.6, p + 0.5), r"\pi^*\text{, empty}", pos="center", gap=0, color=KINDS["acceptor"])
    c.text((11.6, 0.35), r"\strut $\mathrm{CO}$", gap=0)
    c.text((6.9, t - 1.35), r"\strut pulled down", gap=0, color=BETWEEN)
