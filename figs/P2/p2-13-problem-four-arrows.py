"""P2, Chapter 13, for exr:sea-four-arrows. Four steps on the map of the two counts, at a fixed temperature and fixed constants."""

from _p2_13 import CARB, MARK, charge, constants, find_ph

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

K = constants(25.75, 35.0)
START = (2000, 2300)
STEPS = {"P": (2040, 2300), "Q": (2030, 2360), "R": (1960, 2300), "S": (1940, 2231)}


def ph(c, a):
    return find_ph(a * 1e-6, c * 1e-6, K)


assert [round(ph(*p), 2) for p in (START, *STEPS.values())] == [8.03, 7.96, 8.07, 8.10, 8.03]


@figure("p2-13-problem-four-arrows", size=(FULL, 2.8), kind="graph", aspect="auto",
        alt="A map with total carbon across and alkalinity up, with slanting lines of equal pH. Four arrows start at one point. P goes to the "
            "right. Q goes up and a little right. R goes to the left. S goes down to the left, along a line.")
def problem_four_arrows(c):
    f = pl.Frame(c, (1920, 2060), (2220, 2370), box=(1.2, 0.7, 11.4, 5.4))
    f.axes("\\text{total carbon}", "\\text{alkalinity}", xunit="µmol/kg", yunit="µmol/kg", xticks=range(1920, 2061, 40), yticks=range(2220, 2371, 50))
    for i in range(9):
        p = 7.85 + 0.05 * i
        xs = [x / 2 for x in range(3840, 4121) if 2220 <= charge(10 ** -p, x / 2 * 1e-6, K) * 1e6 <= 2370]
        if len(xs) > 20:
            c.segment(*(f(x, charge(10 ** -p, x * 1e-6, K) * 1e6) for x in (xs[0], xs[-1])), color=MARK, width=0.5)
    for name, end in STEPS.items():
        c.arrow(f(*START), f(*end), color=CARB, width=1.8)
        dx, dy = end[0] - START[0], end[1] - START[1]
        n = (dx * dx + dy * dy) ** 0.5
        c.text(f(end[0] + 5 * dx / n, end[1] + 7 * dy / n), name, pos="center", halo=True)
    c.points([f(*START)], color="ink", r=3)
