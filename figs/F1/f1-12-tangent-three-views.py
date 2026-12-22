"""F1, Chapter 12, fig:apx-three-views. A polonium source in three views; which atoms are gone is a simulated run."""

import random

from _f1_12 import EXACT, SHORT, curve, line

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch
from chb.figlib import physics as ph

STEEL = "#8C96A0"
DICE = random.Random(3)
ORDER = list(range(100))
DICE.shuffle(ORDER)
LEFT = round(100 * curve(100))
assert LEFT == 61 and round(100 * line(100)) == 50


@figure("f1-12-tangent-three-views", size=(FULL, 2.6), panels=3, kind="three-views",
        alt="Three views of a polonium source. What you see: a closed steel box with a small disc in it, today and after 100 days, and nothing looks "
            "different. What the particles do: a hundred atoms, of which 61 are still polonium after 100 days and 39 have become lead. What the "
            "symbols say: the exponential gives 0.61 and the straight line 0.50.")
def tangent_three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=10)
    for x, words in ((2.7, "today"), (7.3, "after 100 days")):
        see.rounded_rect(x - 1.7, 2.9, x + 1.7, 6.7, 0.3, fill=tint(STEEL, 0.55), width=1.2)
        see.rounded_rect(x - 1.25, 3.35, x + 1.25, 6.25, 0.2, fill="white", width=0.8)
        see.circle((x, 4.8), 0.72, fill=tint(STEEL, 0.25), width=0.9)
        see.circle((x, 4.8), 0.4, fill=EXACT, color="none", width=0)
        see.text((x, 1.9), words)
    see.text((5, 8.2), "it looks the same", color="muted")
    gone = set(ORDER[LEFT:])
    for i in range(100):
        p = (1.4 + 0.8 * (i % 10), 2.35 + 0.72 * (i // 10))
        do.circle(p, 0.27, fill="white" if i in gone else EXACT, color="muted" if i in gone else EXACT, width=0.7)
    assert 100 - len(gone) == LEFT
    do.circle((1.0, 1.1), 0.27, fill=EXACT, color=EXACT, width=0.7)
    do.text((1.5, 1.1), "polonium", pos="right", gap=0)
    do.circle((5.9, 1.1), 0.27, fill="white", color="muted", width=0.7)
    do.text((6.4, 1.1), "now lead", pos="right", gap=0)
    f = ph.Frame(symbols, (0, 210), (0, 1.05), box=(1.7, 1.6, 9.0, 6.2))
    f.axes("", "", "", "", xticks=(0, 100, 200), xticklabels=("0", "100", r"200\,\mathrm{d}"), yticks=(0, 0.5, 1), over=0.15)
    symbols.curve(f.fn(curve, 0, 205), color=EXACT, width=1.5)
    symbols.curve(f.fn(line, 0, 199.6), color=SHORT, width=1.3)
    symbols.points([f(100, curve(100))], color=EXACT, r=2.6)
    symbols.points([f(100, line(100))], color=SHORT, r=2.6)
    symbols.label((5, 8.8), r"\mathrm{e}^{-kt} = 0.61", pos="center", color=EXACT)
    symbols.label((5, 7.4), r"1 - kt = 0.50", pos="center", color=SHORT)
