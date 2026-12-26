"""S15, Chapter 1, fig:gra-zeros-as-steps. Each zero is one step to the right."""

from _s15 import MARK, page, powers

from chb.figlib import FULL, figure


@figure("s15-01-zeros-as-steps", size=(FULL, 1.45), kind="graph",
        alt="A line with the numbers 1, 10, 100, 1000, 10,000 and 100,000 at equal distances. Under them the powers from 10 to the 0 to 10 to the 5. An arrow over each gap says times 10.")
def steps(c):
    page(c, FULL, 1.45)
    x = powers(c, 1.0, 12.0, 2.0, 0, 5, plain=True)
    for n in range(6):
        c.label((x(10 ** n), 0.85), f"10^{n}", pos="center", color=MARK, size="large")
    for n in range(5):
        a, b = x(10 ** n), x(10 ** (n + 1))
        c.path([(a + 0.1, 2.2), (a + 0.5, 2.55), (b - 0.5, 2.55), (b - 0.1, 2.2)], color=MARK, width=1.0, arrow="->", smooth=True)
        c.label(((a + b) / 2, 2.6), r"\times 10", pos="above", color=MARK, gap=2)
    c.text((6.5, 0.2), "the small number counts the steps from 1", color="mutedtext")
