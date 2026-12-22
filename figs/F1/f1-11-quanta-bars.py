"""F1, Chapter 11, fig:cha-quanta-bars. The chance that one place has 0 to 5 of the five packets."""

from _f1_11 import HEAVY, LIGHT
from _f1_11b import bars
from _f1_11d import FIVE

from chb.figlib import FULL, figure
from chb.figlib import physics as pl


@figure("f1-11-quanta-bars", size=(FULL, 2.2), aspect="auto", panels=2, share=False, kind="graph",
        alt="Left: what many people expect, one bar at 1 packet with all places. Right: the count over the 126 ways, six falling bars: 44, 28, 16, 8, "
            "3 and 1 percent of the places have 0, 1, 2, 3, 4 and 5 packets.")
def quanta_bars(a, b):
    share = [100 * n / 126 for n in FIVE]
    assert [round(x) for x in share] == [44, 28, 16, 8, 3, 1]
    for c, caption, values, color in ((a, "a guess", [0, 100, 0, 0, 0, 0], HEAVY), (b, "the count", share, LIGHT)):
        c.caption = caption
        top = 110 if c is a else 55
        pl.plot_frame(c, -0.7, 5.7, 0, top, x=r"\text{packets}", y=r"\text{places in \%}", xticks=range(6),
                      yticks=(0, 50, 100) if c is a else (0, 20, 40))
        bars(c, values, color)
        for j, x in enumerate(values):
            if x:
                c.text((j, x), f"{x:.0f}", pos="above", gap=2)
