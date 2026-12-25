"""S15, Chapter 1, fig:gra-add-the-steps. To multiply powers of ten, add the steps."""

from _s15 import MARK, ONE, TWO, page, powers

from chb.figlib import FULL, figure

assert 5e4 * 2e-2 == 1e3


@figure("s15-01-add-the-steps", size=(FULL, 2.6), kind="graph",
        alt="Two lines of powers from 1 to 100,000. On the upper one an arrow of three steps and an arrow of two steps reach 10 to the 5. On the lower one an arrow goes four steps to the "
            "right and another one goes two steps back to 10 to the 2.")
def add(c):
    page(c, FULL, 2.6)
    for y, first, second, sums in ((4.45, 3, 2, r"10^3 \times 10^2 = 10^{3+2} = 10^5"), (1.15, 4, -2, r"10^4 \times 10^{-2} = 10^{4-2} = 10^2")):
        x = powers(c, 1.0, 9.0, y, 0, 5)
        c.arrow((x(1), y + 0.35), (x(10 ** first), y + 0.35), color=TWO, width=1.6)
        c.text((x(10 ** first) / 2 + x(1) / 2, y + 0.4), f"{first} steps", pos="above", color=TWO, gap=2)
        a, b = x(10 ** first), x(10 ** (first + second))
        h = 0.35 if second > 0 else 1.05
        c.arrow((a + (0.05 if second > 0 else 0), y + h), (b, y + h), color=ONE, width=1.6)
        c.text(((a + b) / 2, y + h + 0.05), f"{second} steps" if second > 0 else "2 steps back", pos="above", color=ONE, gap=2)
        c.circle((b, y), 0.13, color=MARK, width=1.4, fill="white")
        c.label((5.0, y - 0.9), sums, pos="center")
    c.text((11.4, 4.45), r"\shortstack{to the right\\and right again}", color="mutedtext")
    c.text((11.4, 1.15), r"\shortstack{to the right\\and back}", color="mutedtext")
