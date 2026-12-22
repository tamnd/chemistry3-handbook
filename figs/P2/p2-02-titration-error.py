"""P2, Chapter 2, fig:sol-titration-error. Five simulated titres with their mean, and what the same small error does to the
large volume and to the small one."""

import random
import statistics

from _p2_02 import MARK, tint
from _p2_02_acid import TITRE, V_ACID

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

rnd = random.Random(3)
TITRES = [round((TITRE + rnd.gauss(0, 0.07)) / 0.05) * 0.05 for _ in range(5)]      # simulated: spread 0.07 mL, read to 0.05
MEAN, SD = statistics.mean(TITRES), statistics.stdev(TITRES)
SE = SD / 5 ** 0.5
assert [f"{v:.2f}" for v in TITRES] == ["41.60", "41.70", "41.55", "41.65", "41.60"]
assert (round(MEAN, 2), round(SD, 3), round(SE, 3)) == (41.62, 0.057, 0.025)
assert round(5 / TITRE, 2) == 0.12 and round(5 / V_ACID, 1) == 1.0                  # 0.05 mL as a percentage


@figure("p2-02-titration-error", size=(FULL, 2.3), panels=2, kind="graph",
        alt="Left: five simulated titres between 41.55 and 41.70 millilitres on a number line, with the mean 41.62 and a "
            "narrow band of one standard error, 0.025. Right: two bars. An error of 0.05 millilitres is 0.12 percent of "
            "the titre and 1 percent of the 5 millilitres of vinegar.")
def titration_error(a, b):
    f = pl.Frame(a, (41.48, 41.77), (0, 6), box=(0, 0, 7.4, 4.4))
    p, q = f(MEAN - SE, 0), f(MEAN + SE, 6)
    a.path([p, (q[0], p[1]), q, (p[0], q[1])], closed=True, color=None, width=0, fill=tint(MARK, 0.78))
    f.axes("\\text{titre}", "", xunit="mL", xticks=[41.5, 41.6, 41.7], yticks=[])
    a.segment(f(MEAN, 0), f(MEAN, 6), color=MARK, width=1.2)
    for k, v in enumerate(TITRES):
        a.circle(f(v, 5 - k), 0.13, color=None, fill="ink")
        a.text((-0.15, f(v, 5 - k)[1]), str(k + 1), pos="left", gap=0, color="muted")
    a.text(f(MEAN, 6) + (0, 0.35), "mean 41.62")
    g = pl.Frame(b, (0, 2), (0, 1.25), box=(0, 0, 5.4, 4.4))
    g.axes("", "\\text{error}", yunit="\\%", xticks=[], yticks=[0, 0.5, 1.0], yticklabels=["0", "0.5", "1.0"])
    for k, (share, one, two) in enumerate(((5 / TITRE, "titre", "41.6 mL"), (5 / V_ACID, "vinegar", "5.00 mL"))):
        p, q = g(k + 0.25, 0), g(k + 0.75, share)
        b.path([p, (q[0], p[1]), q, (p[0], q[1])], closed=True, width=0.5, fill=tint(MARK, 0.35))
        b.text((g(k + 0.5, 0)[0], q[1] + 0.35), f"{share:.2f}")
        b.text((g(k + 0.5, 0)[0], -0.45), one)
        b.text((g(k + 0.5, 0)[0], -1.1), two, color="muted")
