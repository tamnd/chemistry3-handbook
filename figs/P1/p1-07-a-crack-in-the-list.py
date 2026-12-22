"""P1, Chapter 7, fig:per-a-crack-in-the-list. The step of the square root of the 1s depth from each element to the next, lithium to argon."""

import math

from _p1_07 import ACC, LEVELS, WARM

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("p1-07-a-crack-in-the-list", size=(FULL, 2.3), kind="graph",
        alt="Fifteen dots, each between two neighbours, from lithium to argon. The step of the square root of the 1s depth lies between 2.7 and 3.5. It goes "
            "up slowly to the right. One dot, from boron to carbon, is far too low: 2.69, where its neighbours have 3.05 and 3.39.")
def crack(c):
    names = list(LEVELS)[2:]
    root = [math.sqrt(LEVELS[s]["1s"][0]) for s in names]
    step = [b - a for a, b in zip(root, root[1:], strict=False)]
    k = names.index("B")
    assert min(step) == step[k] and abs(step[k] - 2.69) < 0.01 and len(step) == 15
    f = ph.Frame(c, (2.4, 18.7), (2.4, 3.6), box=(0, 0, 12, 4.2))
    f.axes("", r"\text{step of the root}", "", "", xticks=range(3, 19), yticks=[2.4, 2.8, 3.2, 3.6], grid=False,
           xticklabels=[rf"\mathrm{{{s}}}" for s in names])
    f.curve(([z + 0.5 for z in range(3, 18)], step), color="muted", width=0.7)
    for i, y in enumerate(step):
        c.point(f(i + 3.5, y), color=WARM if i == k else ACC, r=3.2 if i == k else 2.4)
    c.text((f(k + 3.5, step[k])[0] + 0.25, f(k + 3.5, step[k])[1]), "from single atoms to a solid", pos="right", color=WARM)
    c.view(-1.2, 12.5, -0.8, 4.9)
