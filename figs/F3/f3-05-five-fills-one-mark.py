"""F3, Chapter 5, fig:bud-five-fills-one-mark. Five fills with a right mark and five with a mark that is off."""

from _f3_04 import deviation, mean
from _f3_05 import MEAN, READ, SPREAD

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

HAND = (0.06, -0.11, 0.09, -0.08, 0.04)                # mL, made up
RIGHT, OFF = [10 + e for e in HAND], [10.2 + e for e in HAND]
assert abs(mean(RIGHT) - 10) < 1e-9 and abs(mean(OFF) - 10.2) < 1e-9 and abs(deviation(RIGHT) - deviation(OFF)) < 1e-9


@figure("f3-05-five-fills-one-mark", size=(FULL * 0.95, 1.9), panels=2, cols=2, aspect="auto", kind="graph",
        alt="Two panels with five points each, the volume of a fill against its number. In the first the points lie round the dashed line "
            "of 10 millilitres. In the second they lie in the same pattern round 10.2, all higher by 0.2.")
def five_fills_one_mark(cs):
    for c, values, words in zip(cs, (RIGHT, OFF), ("mark right", "mark off by 0.2 mL"), strict=True):
        f = ph.Frame(c, (0.4, 5.6), (9.8, 10.4))
        f.axes("", "", xticks=(1, 2, 3, 4, 5), yticks=(9.8, 10.0, 10.2, 10.4), over=(0, 0))
        c.text(f(0.4, 10.47), "volume that came out, mL", pos="right", gap=0)
        c.text(f(5.6, 9.68), "fill", pos="left", gap=0)
        c.segment(f(0.4, 10), f(5.6, 10), color="ink", width=0.9, dash="dashed")
        m = mean(values)
        c.segment(f(0.6, m), f(5.4, m), color=SPREAD if values is RIGHT else MEAN, width=1.0)
        c.points([f(i + 1, v) for i, v in enumerate(values)], color=READ, r=2.7)
        c.caption = words
