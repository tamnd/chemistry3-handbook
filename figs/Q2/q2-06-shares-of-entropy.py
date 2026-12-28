"""Q2, Chapter 6, fig:ens-shares. Flight, turning and shaking as parts of one bar for six gases."""

from _q2_06 import FLY, FULL, GREY, SHAKE, SMALL, TURN, figure, key, lifted, page, part, words
from _q2_06_runs import SIX, climb, gas

H = 3.1
NAMES = ("water", "ammonia", "nitrogen", "CO", r"CO$_2$", "butane")
SUMS = [climb(gas(s)) for s in SIX]


@figure("q2-06-shares-of-entropy", size=(FULL, H), kind="graph",
        alt="ALT")
def f(c):
    page(c, H)
    k = 10.4 / 330
    for i, (name, s) in enumerate(zip(NAMES, SUMS, strict=True)):
        y, x = 6.0 - 0.82 * i, 1.9
        words(c, 1.75, y, name, pos="left")
        for v, color in ((s["fly"], FLY), (s["turn"], TURN), (s["shake"], SHAKE)):
            if k * v > 0.03:
                part(c, x, y - 0.27, x + k * v, y + 0.27, color)
            if k * v > 0.9:
                lifted(c, x + k * v / 2, y, f"{v:.0f}", color=color, w=0.32)
            x += k * v
        words(c, x + 0.12, y, f"{s['S']:.0f}", pos="right", size=SMALL)
    key(c, 2.4, 7.0, (("flight", FLY), ("turning", TURN), ("shaking", SHAKE)), step=3.2)
    c.segment((1.9, 1.45), (12.6, 1.45), width=0.9)
    for v in range(0, 301, 50):
        c.segment((1.9 + k * v, 1.45), (1.9 + k * v, 1.35), width=0.8)
        words(c, 1.9 + k * v, 1.1, str(v), size=SMALL)
    words(c, 6.73, 0.45, "entropy in J/(mol K) at 298.15 K and 1 bar, B3LYP-D4 and def2-SVP", size=SMALL, color=GREY)
