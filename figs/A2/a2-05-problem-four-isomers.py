"""A2, Chapter 5, fig:ifr-problem-four-isomers. Four invented curves for four isomers of C5H8O. The pairs stand in the solutions."""

from _a2_05 import FULL, WIDTH, Curve, invented, page, text

from chb.figlib import figure

H = 3.55
FOREST = {1: ((1410, .3, 30), (1265, .2, 30), (1000, .4, 25), (915, .55, 22)), 2: ((1450, .3, 25), (1405, .35, 20), (1150, .6, 28), (960, .25, 25), (835, .25, 25)),
          3: ((1435, .4, 40), (1330, .3, 60), (1050, .8, 45), (935, .3, 30), (640, .55, 60)), 4: ((1405, .5, 22), (1375, .3, 20), (1190, .4, 30), (1120, .45, 25), (985, .5, 25), (965, .4, 20))}
ROWS = {1: ((1725, .85, 22), (2720, .3, 28), (2820, .32, 32), (3080, .28, 22), (2925, .4, 50), (1640, .4, 18)),
        2: ((1750, .9, 22), (2965, .5, 40), (2885, .35, 35)),
        3: ((3340, .7, 260), (3300, .62, 22), (2120, .18, 18), (2945, .5, 45), (2875, .42, 40)),
        4: ((1685, .85, 24), (3080, .22, 24), (2980, .38, 30), (2940, .3, 32), (1620, .5, 18))}


@figure("a2-05-problem-four-isomers", size=(FULL, H), kind="spectrum",
        alt="Four curves with the numbers 1 to 4. Curve 1 has a deep valley at 1725, two small ones at 2720 and 2820 and one above 3000. Curve 2 has a deep valley at 1750 and nothing above 3000. Curve 3 is empty in the middle, with a wide valley at 3340, a needle at 3300 and a tiny valley at 2120. Curve 4 has a deep valley at 1685, one at 1620 and a small one above 3000.")
def isomers(c):
    page(c, FULL, H)
    for k in range(1, 5):
        y = 6.95 - 1.94 * (k - 1)
        last = {"ticks": (4000, 3500, 3000, 2500, 2000, 1500, 1000), "axis": "wavenumber in cm$^{-1}$"} if k == 4 else {}
        s = Curve(c, (0.3, WIDTH - 0.3, y, y + 1.85), invented([*ROWS[k], *FOREST[k]], 4000, 600), 4000, 600, scale=(0.08, 1.0), **last)
        text(c, s.x(3900), y + 0.55, str(k), size="normalsize")
        for v in ((1725, 2720), (1750,), (2120,), (1685, 1620))[k - 1]:
            dx, side = {2720: (0.1, "right"), 1620: (0.3, "below"), 2120: (0, "below")}.get(v, (-0.12, "left"))
            p = s.at(v)
            text(c, p[0] + dx, p[1] + (0.08 if side != "below" else 0), "2820 and 2720" if v == 2720 else str(v), pos=side, gap=3 if side == "below" else 0)
