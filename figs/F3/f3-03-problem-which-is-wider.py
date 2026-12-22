"""F3, Chapter 3, fig:sca-problem-which-is-wider. Three made-up histograms with the same mean."""

from _f3_03 import bars, deviation, mean

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SETS = [{5: 4, 6: 9, 7: 14, 8: 9, 9: 4}, {3: 2, 4: 4, 5: 5, 6: 6, 7: 6, 8: 6, 9: 5, 10: 4, 11: 2},
        {3: 9, 4: 8, 5: 3, 9: 3, 10: 8, 11: 9}]
for _h, _s in zip(SETS, (1.1, 2.2, 3.4), strict=True):
    _v = [k for k, n in _h.items() for _ in range(n)]
    assert len(_v) == 40 and mean(_v) == 7 and round(deviation(_v), 1) == _s


@figure("f3-03-problem-which-is-wider", size=(FULL, 2.1), panels=3, cols=3, aspect="auto", kind="graph",
        alt="Three histograms with bars from 3 to 11. A has five bars, of 4, 9, 14, 9 and 4 readings, round 7. B has nine "
            "low bars from 2 to 6 readings, the highest in the middle. C has three bars at the left and three at the "
            "right, of 9, 8, 3 and 3, 8, 9 readings, and nothing from 6 to 8.")
def which_is_wider(cs):
    for c, h, name in zip(cs, SETS, "ABC", strict=True):
        f = ph.Frame(c, (2, 12), (0, 15.5))
        f.axes("", "", xticks=[3, 5, 7, 9, 11], yticks=[0, 5, 10, 15], grid=False, over=(0.3, 0.3))
        bars(f, h)
        c.text(f(2.5, 17.3), "how many", pos="right", gap=0)
        c.caption = f"set {name}"
