"""F4, Chapter 7, fig:arr-time-line. What a clock sees for each of the two double signs."""

import math

from _f4_arrows import arrow
from _f4_tags import MINUS, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.55
N = 100                                    # molecules N2O4 at the start
END = 19                                   # of them that are split in the end: the tube at 25 °C of P2, Chapter 5
SINGLE, DOUBLE, SAME = 132, 122, 126       # pm: the two bonds of acetic acid (cod2008187), the two of acetate (cod4500141)


def split(t):
    """The part that is split at the time t, on its way to the balance (a way of the first order, for the picture)."""
    return END * (1 - math.exp(-t))


@figure("f4-07-time-line-of-two-signs", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two graphs against time. Left, with the sign of balance: the number of N2O4 falls from 100 to 81 and the number of "
            "NO2 rises from 0 to 38, and then both stay level. Right, with the two-headed arrow: the length of a bond in the "
            "acetate ion is a flat line at 126 pm. A dashed line shows what one would see if the bond jumped between 122 and "
            "132 pm.")
def time_line(c):
    page(c, FULL, H)
    left = ph.Frame(c, (0, 6), (0, 110), box=(1.15, 1.05, 5.9, 5.0))
    left.axes("time", "number", xticks=[], yticks=[0, 50, 100], grid=False)
    left.curve(lambda t: N - split(t), 0, 5.8, color="accent")
    left.curve(lambda t: 2 * split(t), 0, 5.8, color="#B45309")
    c.label(left(3.6, 88), r"\mathrm{N_2O_4}", pos="center", color="accent")
    c.label(left(3.6, 46), r"\mathrm{NO_2}", pos="center", color="#B45309")
    arrow(c, "both-ways", (3.0, 5.8), 1.1, "ink", 1.1)
    right = ph.Frame(c, (0, 6), (118, 136), box=(8.0, 1.05, 12.75, 5.0))
    right.axes("time", "bond", yunit="pm", xticks=[], yticks=[122, 126, 132], grid=False)
    jump = [(0, DOUBLE)]
    for k in range(6):
        level = DOUBLE if k % 2 == 0 else SINGLE
        jump += [(k, level), (k + 1 if k < 5 else 5.8, level)]
    c.path([right(*p) for p in jump], color=MINUS, width=0.8, dash="dashed")
    c.path([right(0, SAME), right(5.8, SAME)], color="accent", width=1.6)
    c.text(right(3.0, 134.3), "if it jumped", color=MINUS)
    arrow(c, "resonance", (9.8, 5.8), 1.1, "ink", 1.1)
