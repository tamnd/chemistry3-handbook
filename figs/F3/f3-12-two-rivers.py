"""F3, Chapter 12, fig:awt-two-rivers. The samples of the river with the lowest mean and of the river with the highest one, by date."""

from datetime import date

from _f3_12 import HEAVY, LIGHT, weight
from _f3_12_rivers import BY, FISHEATING, MEANS, TANANA

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def year(words):
    d = date.fromisoformat(words)
    return d.year + (d.timetuple().tm_yday - 1) / 365.25


ENDS = (year(BY[TANANA][0][0]), year(BY[FISHEATING][-1][0]))
assert 1985 < ENDS[0] < 1985.1 and 1987.6 < ENDS[1] < 1987.7


@figure("f3-12-two-rivers", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="Delta of hydrogen against the date from 1985 to 1988. The ten samples of the Tanana lie between minus 172 and minus 163, "
            "the twelve of Fisheating Creek between minus 12 and plus 11. On the right stand the mean atomic weights, 1.0079555 and 1.0079818.")
def two_rivers(c):
    f = ph.Frame(c, (1985, 1988), (-200, 40))
    f.axes("", "", xticks=(1985, 1986, 1987, 1988), xticklabels=["1985", "1986", "1987", "1988"], yticks=(-200, -150, -100, -50, 0), over=(0, 0))
    c.text(f(1985, 52), "$\\delta$ in ‰", pos="right", gap=0)
    for s, colour, name in ((FISHEATING, HEAVY, "Fisheating Creek, Florida"), (TANANA, LIGHT, "Tanana, Alaska")):
        m = MEANS[s]
        c.path([f(1985, m), f(1988, m)], color=colour, width=0.8, dash="dashed")
        for d, h, _ in BY[s]:
            c.point(f(year(d), h), color=colour, r=2.5)
        c.text(f(1985.08, m + 24 if s == TANANA else m - 24), name, pos="right", gap=0, color=colour)
        c.text(f(1988.05, m), f"{weight(m):.7f}", pos="right", gap=0, color=colour)
