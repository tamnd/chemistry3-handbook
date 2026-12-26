"""I2, Chapter 8, fig:mlo-problem-three. Three drawings of the lower shelf with a ligand, to judge."""

from _i2_08 import AIMS, BETWEEN, flight, page, panel, tie
from chb.figlib import FULL, figure


@figure("i2-08-problem-three-drawings", size=(FULL, 2.3), aspect="auto", kind="energy-profile",
        alt="Three drawings of the two shelves without and with a ligand that is a pi donor. A: the lower shelf goes up, the upper stays, the gap is smaller. B: the lower shelf goes down, the gap is larger. C: both shelves go up by the same "
            "amount, the gap is the same.")
def problem_three_drawings(c):
    page(c, FULL, 2.3)
    for k, (letter, dt, de) in enumerate((("A", 0.8, 0.0), ("B", -0.8, 0.0), ("C", 0.8, 0.8))):
        x0 = 0.15 + 4.42 * k
        panel(c, x0, 0.1, x0 + 4.25, 5.7)
        c.text((x0 + 0.35, 5.3), rf"\strut \textbf{{{letter}}}", gap=0)
        for x, t, e, words in ((x0 + 1.1, 0, 0, "without"), (x0 + 3.1, dt, de, "with a donor")):
            flight(c, x, 2.05 + t, 3, BETWEEN, w=0.4, gap=0.08)
            flight(c, x, 3.95 + e, 2, AIMS, w=0.4, gap=0.08)
            c.text((x, 0.55), r"\strut " + words, gap=0, color="muted")
        tie(c, (x0 + 1.85, 2.05), (x0 + 2.35, 2.05 + dt))
        tie(c, (x0 + 1.6, 3.95), (x0 + 2.6, 3.95 + de))
