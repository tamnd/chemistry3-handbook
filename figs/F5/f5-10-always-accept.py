"""F5, Chapter 10: the share of the upper level with the rule and without it."""

import math

from _f5_10 import BAD, CHOSEN, Dice, Frame, page, says, two_levels

from chb.figlib import FULL, figure


def share(record):
    up, out = 0, []
    for i, level in enumerate(record, 1):
        up += level
        out.append((i, up / i))
    return out


@figure("f5-10-always-accept", size=(FULL, 2.5), kind="graph",
        alt="The share of the upper level against the number of moves up to 2000. The line that follows the rule jumps at first and then settles near "
            "0.27, on a dashed line. The line that keeps every move goes to 0.5 at once and stays there.")
def always(c):
    page(c, FULL, 2.5)
    f = Frame(c, (1.15, 1.05, 13.2, 5.65), (0, 2000), (0, 0.65), range(0, 2001, 500), (0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6), xlabel="moves", ylabel="share on the upper level",
              ynames=("0", "0.1", "0.2", "0.3", "0.4", "0.5", "0.6"))
    good, bad = [], []
    two_levels(1.0, 2000, Dice(10), record=good)
    two_levels(1.0, 2000, Dice(10), keep_all=True, record=bad)
    q = 1 / (1 + math.e)
    f.line([(0, q), (2000, q)], color="ink", width=0.9, dash="dashed")
    for record, color, first, all_to, step in ((bad, BAD, 3, 20, 2), (good, CHOSEN, 2, 60, 5)):
        f.line([p for p in share(record) if p[0] <= all_to or p[0] % step == 0][first:], color=color, width=1.6)
    assert abs(share(good)[-1][1] - q) < 0.03 and share(bad)[-1][1] == 0.5
    says(c, 5.6, f(0, 0.55)[1], "every move is kept: 0.500, and wrong", color=BAD)
    says(c, 5.6, f(0, 0.35)[1], "with the rule", color=CHOSEN)
    says(c, 5.6, f(0, 0.19)[1], "dashed: 0.269, the law of Boltzmann")
