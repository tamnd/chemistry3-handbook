"""I2, Chapter 1, fig:wer-yellow-chain. The yellow salt as Jørgensen drew it."""

from _i2_01 import chain, f, page

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("i2-01-chain-of-ammonia", size=(FULL, 2.05), aspect="auto", kind="structure",
        alt="A cobalt with three arms. The arm up has one ammonia and then a chlorine, the arm down has one ammonia and then a chlorine, and "
            "the arm to the right has four ammonia in a row and then a chlorine. The four are marked: the group of four.")
def chain_of_ammonia(c):
    page(c, FULL, 2.05)
    x, y, step = 3.6, 2.6, 1.05
    chain(c, x, y, "Co", ("Cl", "Cl", "Cl"), (1, 1, 4), step=step, r=0.39, rm=0.4, mark=False)
    c.brace((x + 0.62 * step, y + 0.55), (x + 4.38 * step, y + 0.55), "the group of four", math=False)
    c.text((x - 0.65, y), "three hands", pos="left", gap=0, color="muted")
    c.text((x + 0.6, y + 2 * step), "one ammonia, then a chlorine", pos="right", gap=0, color="muted")
    c.text((x + 0.6, y - 2 * step), "one ammonia, then a chlorine", pos="right", gap=0, color="muted")
    c.label((11.4, y), f("CoCl3.6NH3"), pos="center", gap=0)
