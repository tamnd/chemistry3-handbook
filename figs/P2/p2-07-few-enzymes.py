"""P2, Chapter 7, fig:cat-few-enzymes. Conversions for each enzyme, simulated with a coin for each enzyme and each second.

Heads is one step, and two steps are one conversion. The seed is fixed."""

import random

from _p2_07 import MARK, YEAST

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

SECONDS, CROWDS = 100, (1, 10, 100)


def game(many, seed):
    """Conversions for each enzyme after 0, 1, ... 100 s."""
    rnd, heads, out = random.Random(seed), [0] * many, [0.0]
    for _ in range(SECONDS):
        heads = [h + (rnd.random() < 0.5) for h in heads]
        out.append(sum(h // 2 for h in heads) / many)
    return out


GAMES = {n: [game(n, 100 * n + k) for k in range(3)] for n in CROWDS}
_ends = [game(1, 5000 + k)[-1] for k in range(4000)]
_mean = sum(_ends) / len(_ends)
_scatter = (sum((x - _mean) ** 2 for x in _ends) / (len(_ends) - 1)) ** 0.5
assert abs(_mean - 24.75) < 0.2 and abs(_scatter - 2.5) < 0.1, (_mean, _scatter)   # half a head is lost at the end of half the games


@figure("p2-07-few-enzymes", size=(FULL, 2.2), panels=3, aspect="auto", share=True, kind="graph",
        alt="Three graphs of the conversions for each enzyme against time, up to 100 seconds. With 1 enzyme three stairs lie apart and "
            "end some conversions above or below 25. With 10 enzymes the lines lie closer. With 100 enzymes they lie on the dashed line.")
def few_enzymes(*panels):
    for k, (c, n) in enumerate(zip(panels, CROWDS, strict=True)):
        pl.plot_frame(c, 0, 100, 0, 32, x="t", y="", xunit="s", xticks=(0, 50, 100), yticks=(0, 10, 20, 30))
        for run in GAMES[n]:
            pts = [(0, run[0])]
            for t in range(1, SECONDS + 1):
                pts += [(t, run[t - 1]), (t, run[t])]
            c.path(pts, color=YEAST, width=0.9)
        c.segment((0, 0), (100, 25), color=MARK, width=1.2, dash="dashed")
        c.caption = f"{n} enzyme" + ("" if n == 1 else "s")
    panels[0].text((0, 32), "conversions, simulated", pos="above right", gap=5)
