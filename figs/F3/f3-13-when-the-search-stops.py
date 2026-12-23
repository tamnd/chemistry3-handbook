"""F3, Chapter 13, fig:con-when-the-search-stops. Simulated titrations of a vinegar, with one rule for everybody and with a search that stops near the label.

Simulated: the vinegar has 5.4 percent and its label says 5. One titration scatters by 0.15, and one half of them have a mistake on top, which
scatters by 0.6. To search means here to do the work again, with a new chance of a mistake. Above, everybody does the work a second time and
reports the second result. Below, only a person who is more than 0.3 from the label does it again, up to three times.
"""

import random

from _f3_13 import FIXED, OTHER, READ

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

LABEL, TRUE, NEAR, PEOPLE = 5.0, 5.4, 0.3, 100


def titrate(rng):
    return rng.gauss(TRUE, 0.15) + (rng.gauss(0, 0.6) if rng.random() < 0.5 else 0)


def same_rule(rng):
    titrate(rng)
    return titrate(rng)


def stop_near_label(rng):
    v = titrate(rng)
    for _ in range(3):
        if abs(v - LABEL) <= NEAR:
            break
        v = titrate(rng)
    return v


def heap(rule, n, seed):
    rng = random.Random(seed)
    return [round(rule(rng), 1) for _ in range(n)]


HEAPS = [("the same rule for everybody", heap(same_rule, PEOPLE, 7), READ), ("a search only far from the label", heap(stop_near_label, PEOPLE, 7), OTHER)]
MEANS = [sum(h) / PEOPLE for _, h, _ in HEAPS]
LONG = [sum(heap(rule, 20000, 1)) / 20000 for rule in (same_rule, stop_near_label)]
assert [f"{v:.1f}" for v in LONG] == ["5.4", "5.2"] and [f"{v:.2f}" for v in MEANS] == ["5.45", "5.22"]


@figure("f3-13-when-the-search-stops", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Two heaps of one hundred dots each, on one axis from 4 to 7 percent. A dashed line at 5.0 is the label, and a full line at 5.4 is the true "
            "value. The upper heap stands round the true value. The lower heap is higher and stands between the label and the true value.")
def when_the_search_stops(c):
    f = ph.Frame(c, (3.55, 7.4), (-7.5, 53))
    for (words, values, colour), base in zip(HEAPS, (28, 0), strict=True):
        c.path([f(3.75, base), f(7.05, base)], width=0.8)
        for k in range(38, 71):
            for i in range(values.count(k / 10)):
                c.point(f(k / 10, base + 0.75 + 1.18 * i), color=colour, r=1.6)
        c.text(f(5.95, base + 17), words, pos="right", gap=0, color=colour)
    c.path([f(LABEL, 0), f(LABEL, 50.5)], color="muted", width=0.9, dash="dashed")
    c.path([f(TRUE, 0), f(TRUE, 50.5)], color=FIXED, width=1.0)
    c.text(f(LABEL, 51), "label", pos="left", gap=2, color="muted")
    c.text(f(TRUE, 51), "true value", pos="right", gap=3, color=FIXED)
    for v in (4, 5, 6, 7):
        c.tick(f(v, 0))
        c.text(f(v, 0), str(v), pos="below", gap=3)
    c.text(f(5.4, -6.6), "result, percent", pos="center")
