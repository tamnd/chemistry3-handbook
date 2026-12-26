"""O3, Chapter 13: answer fork on paper."""

from _o3_13 import FOUR, IN, INK, OUT, fallen, fork_paper, page, words
from chb.figlib import FULL, figure


@figure("o3-13-answer-fork-on-paper", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="The same map with the four ways. A runs along the top of the ridge to the right edge. B slides to the middle and "
            "ends a little to the right of the ridge. C crosses the middle and ends in the left valley. D ends in the right "
            "valley.")
def answer_fork_on_paper(c):
    page(c, FULL, 2.75)
    m = fork_paper(c)
    for name, (vx, vy, y) in FOUR.items():
        pts, side = fallen(vx, vy, y)
        w = m.way(pts, colour={"A": INK, "B": OUT, "C": IN, "D": "#6B2F8A"}[name], dash={"A": "solid", "B": "dashed", "C": "solid", "D": "dash dot"}[name])
        assert name == "A" or side == {"B": "right", "C": "left", "D": "right"}[name]
        words(c, 10.25, w[-1][1] + {"A": 0.13, "B": -0.13}.get(name, 0), name, pos="right")
