"""F1, Chapter 11, fig:cha-prob-bars. Fifty throws of 20 coins, three times. One set is invented."""

import random

from _f1_11 import LIGHT
from _f1_11b import bars, spread

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl

SEEDS = {"a": 4, "c": 9}
INVENTED = {8: 5, 9: 12, 10: 17, 11: 11, 12: 5}


def throws(seed):
    rng, out = random.Random(seed), [0] * 21
    for _ in range(50):
        out[sum(rng.random() < 0.5 for _ in range(20))] += 1
    return out


SETS = {"a": throws(SEEDS["a"]), "b": [INVENTED.get(k, 0) for k in range(21)], "c": throws(SEEDS["c"])}


@figure("f1-11-prob-bars", size=(FULL, 2.2), aspect="auto", panels=3, share=False, kind="graph",
        alt="Three bar charts of the heads of 20 coins in 50 throws. " + " ".join(
            f"({name}) " + ", ".join(f"{x} at {k}" for k, x in enumerate(v) if x) + "." for name, v in SETS.items()))
def prob_bars(*panels):
    for c, (name, v) in zip(panels, SETS.items(), strict=True):
        assert sum(v) == 50
        mean, s = spread(v)
        assert abs(mean - 10) < 0.65 and (s < 1.3 if name == "b" else 1.85 < s < 2.6)
        c.caption = ""
        pl.plot_frame(c, 2.4, 17.6, 0, 20, x=r"\text{heads}", y=r"\text{throws}" if name == "a" else "", xticks=(5, 10, 15), yticks=(0, 5, 10, 15, 20), grid=False)
        bars(c, v, tint(LIGHT, 0.15))
