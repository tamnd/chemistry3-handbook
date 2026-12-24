"""I2, Chapter 1, fig:wer-chain-silver. The four salts: loose chloride of the chain, of the bracket, and what silver finds."""

from _i2_01 import FOUR, f, loose, page

from chb.figlib import FULL, figure
from chb.figlib import table as tb

COLOURS = "real"
ARMS = {"luteo": (1, 1, 4), "roseo": (1, 1, 4), "purpureo": (0, 1, 4), "praseo": (0, 0, 4)}      # in roseo a water takes the place of one ammonia


@figure("i2-01-chain-explains-silver", size=(FULL, 1.75), aspect="auto", kind="story",
        alt="A table of four salts with the free chloride that the chain foretells, that the bracket foretells, and that silver finds at once. "
            "Yellow: 3, 3, 3. Rose: 3, 3, 3. Purple: 2, 2, 2. Green: 1, 1, 1. All three columns agree in each row.")
def chain_explains_silver(c):
    page(c, FULL, 1.75)
    rows = [[word, f(new), str(loose(ARMS[name])), str(silver), str(silver)] for name, word, _, _, _, _, new, silver in FOUR]
    assert all(r[2] == r[3] == r[4] for r in rows)
    t = tb.Table(c, rows, head=["salt", "formula of today", "the chain", "the bracket", "silver finds"], height=0.76,
                 widths=[1.9, 3.8, 2.3, 2.4, 2.6], at=(0.2, 4.15), align=["left", "left", "center", "center", "center"])
    for k, (_, _, colour, *_) in enumerate(FOUR):
        t.tint(row=k, col=0, color=colour, k=0.55)
    t.tint(col=4, color="#64748B", k=0.88)
