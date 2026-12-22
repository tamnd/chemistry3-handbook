"""F2, Chapter 6, fig:bat-twelve-percent. Four numbers of the report on Morganton [@csb2007]: how much more than in the normal batch."""

from _f2_06 import COLD, HOT

from chb.figlib import FULL, figure

ROWS = (("size of the batch", 1.12, "1.12"), ("strength at the start", 1.27, "1.27"), ("reacting substance at the start", 1.45, "1.45"), ("heat in each second", 2.3, "at least 2.3"))


@figure("f2-06-twelve-percent", size=(FULL, 2.2), kind="graph",
        alt="Four bars, each compared with the normal batch, which is 1. The size of the batch is 1.12, the strength at the start 1.27, the reacting substance in the vessel at the start 1.45, and the heat in each second at least 2.3.")
def bars(c):
    c.view(0, 16, -0.9, 5.0)

    def x(v):
        return 5.9 + 3.6 * v
    for i, (name, v, words) in enumerate(ROWS):
        y = 4.3 - 1.1 * i
        c.path([(x(0), y - 0.32), (x(v), y - 0.32), (x(v), y + 0.32), (x(0), y + 0.32)], closed=True, color=None, fill=HOT if i == 3 else COLD)
        c.text((5.6, y), name, pos="left", gap=0, size="small")
        c.text((x(v) + 0.2, y), words, pos="right", gap=0, size="small")
    c.segment((x(0), 0.4), (x(0), 4.9), width=1.0)
    c.segment((x(1), 0.4), (x(1), 4.9), width=1.0, dash="dashed")
    c.text((x(1), -0.1), "normal batch = 1", gap=0, size="small")
