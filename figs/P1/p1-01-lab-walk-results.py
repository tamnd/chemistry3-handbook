"""P1, Chapter 1, fig:ato-lab-walk-results. Five simulated runs of the lab with twenty coins, the law, and the usual stray."""

from _p1_01 import GRAIN, MARK, STOPS, coin_rows, coin_squares

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import physics as ph

OURS = coin_squares(coin_rows())
assert [round(v, 1) for v in OURS] == [4.0, 7.0, 17.2, 24.0]
OTHERS = [coin_squares(coin_rows(seed)) for seed in (1906, 1907, 1908, 1909)]
STRAY = [((2 * n * n - 2 * n) / 20) ** 0.5 for n in STOPS]        # the exact standard deviation of a mean of 20 squares
MANY = [coin_squares(coin_rows(10 ** 6 + s)) for s in range(2000)]
for i, n in enumerate(STOPS):
    inside = sum(abs(m[i] - n) <= STRAY[i] for m in MANY) / len(MANY)
    assert 0.63 < inside < 0.75


@figure("p1-01-lab-walk-results", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="The mean square of the place against the number of coins, from 0 to 21. A straight line goes through zero and "
            "20 at 20 coins. Around it a shaded band gets wider, from 3 to 5 at 4 coins and from 14 to 26 at 20 coins. "
            "Large dots stand at 4, 7, 17.2 and 24, and small dots of four other runs scatter around the line.")
def lab_walk_results(c):
    f = ph.Frame(c, (0, 22), (0, 32))
    f.axes(r"\text{number of coins}", r"\text{mean square of the place}", "", "", xticks=(0, *STOPS), yticks=range(0, 31, 5))
    n, s = (0, *STOPS), (0, *STRAY)
    c.path([(a, a - b) for a, b in zip(n, s, strict=True)] + [(a, a + b) for a, b in reversed(list(zip(n, s, strict=True)))],
           closed=True, color=None, fill=tint(MARK, 0.8), layer=BACK)
    c.path([(0, 0), (21, 21)], color=MARK, width=1.3)
    for run in OTHERS:
        for a, v in zip(STOPS, run, strict=True):
            c.point((a, v), r=1.4, color="muted")
    for a, v in zip(STOPS, OURS, strict=True):
        c.point((a, v), r=3.0, color=GRAIN)
    c.text((11.2, 8.2), "the law", pos="right", color=MARK)
