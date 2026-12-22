"""P1, Chapter 7, fig:per-long-table. The table with 32 columns, nothing cut out."""

from _p1_07 import BLOCK, NOBLE, block, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el

START = {"s": 1, "f": 3, "d": 17, "p": 27}


@figure("p1-07-long-table", size=(FULL, 1.75), kind="periodic-table",
        alt="The periodic table 32 columns wide. The s block has the columns 1 and 2, the f block 3 to 16, the d block 17 to 26 and the "
            "p block 27 to 32. Hydrogen stands at the far left and helium at the far right.")
def long_table(c):
    seen = set()
    for s in el.SYMBOLS:
        z, p = el.element(s).number, ch.period(s)
        k = block(z)
        left = NOBLE[p] - z                                   # the places that follow in the row
        x = z - NOBLE[p - 1] if k == "s" else 32 - left
        if s == "He":
            x = 32
        assert s == "He" or START[k] <= x < START[k] + {"s": 2, "p": 6, "d": 10, "f": 14}[k]
        assert (x, p) not in seen
        seen.add((x, p))
        c.polygon([(x - 0.47, -p - 0.47), (x + 0.47, -p - 0.47), (x + 0.47, -p + 0.47), (x - 0.47, -p + 0.47)],
                  fill=tint(BLOCK[k], 0.72), color=BLOCK[k], width=0.5)
    for k, (x, n) in {"s": (1.5, 2), "f": (9.5, 14), "d": (21.5, 10), "p": (29.5, 6)}.items():
        c.label((x, -7.5), rf"\mathrm{{{k}}}", pos="below", gap=3, size="normalsize", color=BLOCK[k])
    for s, x in (("H", 1), ("He", 32)):
        c.label((x, -1), rf"\mathrm{{{s}}}", pos="center", size="footnotesize", tick=True)
    c.view(0.3, 32.7, -8.6, -0.4)
