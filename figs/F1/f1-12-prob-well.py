"""F1, Chapter 12, fig:apx-prob-well. The energy of a made-up bond on squared paper."""

from _f1_12 import EXACT
from _f1_12d import well

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("f1-12-prob-well", size=(WIDE, 3.2), kind="graph",
        alt="The energy of a bond against its stretch, on squared paper with lines each 2 kJ/mol. The curve is zero at the stretch 0. "
            "It is at 17.5 kJ/mol for 10 pm shorter and at 12 kJ/mol for 10 pm longer.")
def prob_well(c):
    f = ph.Frame(c, (-15, 15), (0, 31), box=(0, 0, 13.4, 10.0))
    for y in range(0, 31, 2):
        c.segment(f(-15, y), f(15, y), color="light", width=0.5)
    for x in range(-15, 16):
        c.segment(f(x, 0), f(x, 30), color="light", width=0.5)
    f.axes("", "", "", "", xticks=(-15, -10, -5, 0, 5, 10, 15), yticks=(0, 10, 20, 30), over=0.25)
    c.curve(f.fn(well, -12.7, 15), color=EXACT, width=1.9)
    assert 29 < well(-12.7) < 30.5
    c.text((13.9, 0), "pm", pos="right", gap=0)
    c.text((0.3, 10.7), "kJ/mol", pos="right", gap=0)
