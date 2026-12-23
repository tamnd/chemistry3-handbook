"""P1, Chapter 4, fig:nuc-two-pushes. The push of the plates and the push of the coils on a moving charge, over its speed,
with the fields of the first line in the second table of thomson1897."""

from _p1_04 import NEG, POS, TH_B, TH_FIELD, TH_SPEED

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

MEET = TH_SPEED / 1e7                   # in 10 000 km/s
assert f"{MEET:.2f}" == "2.73" and round(TH_FIELD) == 15000 and round(TH_B * 5e7 / 1000, 1) == 27.5


@figure("p1-04-two-pushes", size=(WIDE, 2.2), aspect="auto", kind="graph",
        alt="A graph of the push on each coulomb over the speed from 0 to 50,000 kilometres per second. The push of the "
            "plates is a level line at 15,000 newtons. The push of the coils is a straight line that starts at zero. The "
            "two lines cross at 27,300 kilometres per second. Left of the crossing the plates win, right of it the coils.")
def two_pushes(c):
    pl.plot_frame(c, 0, 5, 0, 29, x=r"\text{speed, }10{,}000\text{ km/s}", y=r"\text{push on each coulomb, 1000 N}", xticks=(1, 2, 3, 4, 5),
                  yticks=(0, 5, 10, 15, 20, 25))
    e = TH_FIELD / 1000
    c.segment((0, e), (5, e), color=POS, width=1.4)
    c.segment((0, 0), (5, TH_B * 5e7 / 1000), color=NEG, width=1.4)
    c.segment((MEET, 0), (MEET, e), color="muted", width=0.8, dash="dashed")
    c.point((MEET, e), color="ink", r=2.4)
    c.text((0.55, e), "the plates", pos="above", gap=3, color=POS)
    c.text((4.1, 22.6), "the coils", pos="left", gap=8, color=NEG)
    c.text((0.85, 12.3), "too slow", pos="center")
    c.text((4.2, 17.6), "too fast", pos="center")
