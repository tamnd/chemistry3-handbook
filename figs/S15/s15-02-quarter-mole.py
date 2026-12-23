"""S15, Chapter 2, fig:doz-quarter-mole. One mole, half a mole and a quarter of a mole as bars."""

from _s15 import MARK, page
from _s15_02 import N_A, sci

from chb.figlib import figure, tint

SIZE = (5.0, 1.55)
FULL_BAR = 7.4


@figure("s15-02-quarter-mole", size=SIZE, kind="drawing",
        alt="Three bars under each other. The first, 1 mol, is the longest and stands for 6.02 times ten to the 23 molecules. The second, 0.5 mol, is half as long, with 3.01 times ten to the 23. "
            "The third, 0.25 mol, is a quarter as long, with 1.51 times ten to the 23.")
def bars(c):
    page(c, *SIZE)
    for k in range(5):
        x = 1.9 + FULL_BAR * k / 4
        c.segment((x, 0.2), (x, 3.75), color="muted", width=0.5, dash="dashed")
    for y, n in ((3.1, 1), (1.95, 0.5), (0.8, 0.25)):
        c.rounded_rect(1.9, y - 0.36, 1.9 + FULL_BAR * n, y + 0.36, 0.03, color=MARK, width=1.0, fill=tint(MARK, 0.7))
        c.text((1.65, y), f"{n} mol", pos="left", gap=0)
        c.label((1.9 + FULL_BAR * n + 0.2, y), sci(n * N_A), pos="right", gap=0)
