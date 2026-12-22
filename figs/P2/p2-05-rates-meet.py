"""P2, Chapter 5, fig:far-rates-meet. The two rates in the mixture of one mole of acid and one mole of alcohol."""

from _p2_05 import BACKWARD, K_ESTER, RATE, ester

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl


def forth(t):
    return 1000 * RATE * (1 - ester(t)) ** 2


def back(t):
    return 1000 * RATE * ester(t) ** 2 / K_ESTER


assert abs(forth(4000) - back(4000)) < 1e-6 and f"{forth(4000):.2f}" == "0.64" and f"{forth(0):.2f}" == "5.75"
assert f"{forth(190):.2f} {back(190):.2f}" == "1.44 0.36"


@figure("p2-05-rates-meet", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="Two rates in millimoles per day against the time from 0 to 800 days. The rate of the forward reaction starts at "
            "5.75 and falls. The rate of the backward reaction starts at zero and rises. They join at 0.64 and stay there.")
def rates_meet(c):
    pl.plot_frame(c, 0, 800, 0, 6, x="t", y="", xunit="days", xticks=(0, 200, 400, 600, 800), yticks=(0, 1, 2, 3, 4, 5, 6))
    c.curve([(t, forth(t)) for t in range(0, 801, 4)], color="accent")
    c.curve([(t, back(t)) for t in range(0, 801, 4)], color=BACKWARD)
    c.text((95, 3.1), "ester forms", pos="right", gap=0, color="accent")
    c.text((250, 0.22), "ester breaks", pos="right", gap=0, color=BACKWARD)
    c.text((800, 0.64), "0.64", pos="above left", gap=4)
    c.text((0, 6), "mmol in a day", pos="above", gap=14)
