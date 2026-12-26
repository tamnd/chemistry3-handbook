"""M1, Chapter 7: check hotter."""

from _m1_07 import page, sheet

from chb.figlib import FULL, figure


H = 1.6


@figure("m1-07-check-hotter", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table with the columns change, speed and length. The changes are warmer, colder, more starter and more monomer. The other two columns are empty.")
def hotter(c):
    page(c, FULL, H)
    sheet(c, 1.3, 3.85, (4.2, 3.4, 3.4), (("what you change", "speed", "length"), ("warmer", "", ""), ("colder", "", ""), ("more starter", "", ""), ("more monomer", "", "")), high=0.7)
    for x in (5.5, 8.9):
        c.segment((x, 3.85), (x, 0.35), color="light", width=0.8)
