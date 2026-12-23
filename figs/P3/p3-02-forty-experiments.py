"""P3, Chapter 2, fig:acc-forty. The forty rises of 1850 after the correction for the room (data/P3/joule-1850)."""

import statistics as st

from _p3 import STRUT, tint
from _p3_01 import rows
from _p3_02 import COOL, HOT

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

DATA = "data/P3/joule-1850/extract/water.csv"
LOSS = 0.04654                               # the part of the difference to the room that a trial gains or loses


def corrected():
    """Rise of the trial minus what the room gives: as Joule does it, with the forty trials at rest."""
    r = rows(DATA)
    rest = [q["rest_end_F"] - q["rest_start_F"] for q in r]
    gap = [(q["rest_start_F"] + q["rest_end_F"]) / 2 - q["rest_air_F"] for q in r]
    base = st.mean(rest) + LOSS * st.mean(gap)
    return [q["end_F"] - q["start_F"] + LOSS * ((q["start_F"] + q["end_F"]) / 2 - q["air_F"]) - base for q in r]


RISES = corrected()
MEAN, SD = st.mean(RISES), st.stdev(RISES)
assert len(RISES) == 40 and round(MEAN, 3) == 0.563 and round(SD, 3) == 0.009
assert round(min(RISES), 3) == 0.543 and round(max(RISES), 3) == 0.591


@figure("p3-02-forty-experiments", size=(FULL, 2.6), kind="graph", aspect="auto",
        alt="Forty points, one for each experiment, between 0.543 and 0.591 degrees Fahrenheit. They lie without any order around a line at 0.563, and most of them are in a band of 0.009 on each side.")
def forty(c):
    ph.plot_frame(c, 0, 42, 0.53, 0.60, x=r"\mathrm{experiment}", y=r"\mathrm{rise}", yunit=r"{}^{\circ}F", xticks=(1, 10, 20, 30, 40), yticks=(0.54, 0.56, 0.58, 0.60),
                  yticklabels=("0.54", "0.56", "0.58", "0.60"))
    c.polygon([(0, MEAN - SD), (41, MEAN - SD), (41, MEAN + SD), (0, MEAN + SD)], fill=tint(COOL, 0.86), color=None)
    c.segment((0, MEAN), (41, MEAN), color=COOL, width=1.6)
    c.points(list(enumerate(RISES, 1)), color=HOT, r=2.6)
    c.text((41.3, MEAN), STRUT + "0.563", pos="right", gap=0, color=COOL)
