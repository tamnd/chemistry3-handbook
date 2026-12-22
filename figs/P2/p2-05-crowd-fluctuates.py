"""P2, Chapter 5, fig:far-crowd-fluctuates. Coins that turn with the roll of a die: 24 coins jump, 10 000 hardly move. Simulated."""

from _p2_05 import BACKWARD, crowd

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

ROUNDS = 40
RUNS = [(24, crowd(24, ROUNDS, 5), crowd(24, ROUNDS, 8, start=24)), (10000, crowd(10000, ROUNDS, 1), crowd(10000, ROUNDS, 2, start=10000))]
for n, up, down in RUNS:                               # the mean of the last 30 rounds is 2/3, within four standard errors
    spread = (n * 2 / 9) ** 0.5
    for run in (up, down):
        mean = sum(run[11:]) / 30
        assert abs(mean - 2 * n / 3) < 4 * spread * (3 / 30) ** 0.5        # one round keeps one half of a deviation, so the factor 3


@figure("p2-05-crowd-fluctuates", size=(FULL, 2.6), panels=2, aspect="auto", share=True, kind="graph",
        alt="Two graphs of the part of tails against the round, from 0 to 40, simulated. One run starts with heads only and one "
            "with tails only. With 24 coins both lines jump up and down around two thirds. With 10000 coins both are smooth and "
            "stay at two thirds after ten rounds.")
def crowd_fluctuates(*panels):
    for c, (n, up, down) in zip(panels, RUNS, strict=True):
        pl.plot_frame(c, 0, ROUNDS, 0, 1, x="\\text{round}", y="", xticks=(0, 10, 20, 30, 40), yticks=(0, 0.5, 1))
        c.segment((0, 2 / 3), (ROUNDS, 2 / 3), color="muted", width=0.8, dash="dashed")
        c.path([(i, v / n) for i, v in enumerate(up)], color="accent", width=1.2)
        c.path([(i, v / n) for i, v in enumerate(down)], color=BACKWARD, width=1.2)
        c.caption = f"{n:,} coins".replace(",", " ")
        c.text((0, 1), "part of tails", pos="above", gap=14)
