"""S15, Chapter 8, fig:yld-lab-salt-table. The balance for the salt with one invented run and a column for the reader."""

from _s15 import MARK, page, table
from _s15_08 import MADE

from chb.figlib import FULL, figure

HEAP, PLATE, PAPER = 9.31, 9.62 - 9.31, 0.93 - 0.71
SUM = HEAP + PLATE + PAPER
assert f"{PLATE:.2f} {PAPER:.2f} {SUM:.2f} {10 - SUM:.2f} {HEAP / 10:.2f}" == "0.31 0.22 9.84 0.16 0.93"


@figure("s15-08-lab-salt-table", size=(FULL, 1.95), kind="drawing",
        alt="A table with an invented run and an empty column for your numbers. Salt at the start 10.00 g. The heap 9.31 g. Sticks to the plate 0.31 g. In the filter 0.22 g. Together 9.84 g. Still missing 0.16 g.")
def f(c):
    page(c, FULL, 1.95)
    rows = (("salt at the start", "10.00 g", ""), ("the heap", "9.31 g", ""), ("sticks to the plate", "0.31 g", r"9.62 $-$ 9.31"), ("in the filter", "0.22 g", r"0.93 $-$ 0.71"), ("together", "9.84 g", ""), ("still missing", "0.16 g", r"10.00 $-$ 9.84"))
    table(c, 0.2, 4.8, (3.9, 2.8, 3.1, 3.2), [[a, b, d, None] for a, b, d in rows], heads=("what", "an invented run", "how", "yours"), high=0.65, head=0.65, colours=(None, MADE, None, None, None, MARK))
