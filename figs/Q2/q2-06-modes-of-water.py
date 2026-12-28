"""Q2, Chapter 6, fig:ens-modes-of-water. The still picture of the moving figure: the three motions of water with their numbers."""

from _q2_06 import FULL, GREY, HYBRID, MEASURED, SHAKE, figure, models, molecules, page, words
from _q2_06_runs import gas

H = 3.0
REST = ((0, 0.30, 0), (-0.7575, -0.2865, 0), (0.7575, -0.2865, 0))
# The ways of O, H and H in pm in the lowest state, from the springs of P5 (figs/P5/_p5_06.py), from the low wave to the high one.
WAYS = (((0, -0.657), (-4.673, 5.214), (4.673, 5.214)), ((0, 0.366), (-3.654, -2.908), (3.654, -2.908)), ((0.4527, 0), (-3.592, -2.781), (-3.592, 2.781)))
assert all(abs(15.995 * w[0][k] + 1.008 * (w[1][k] + w[2][k])) < 0.02 for w in WAYS for k in (0, 1))        # the middle of the masses rests
WAVES, BANDS, CURVES = gas("water", "B3LYP")["waves"], (1595, 3657, 3756), (1649, 3832, 3943)                 # cccbdb2022
VIEW = {"turn": 0, "tilt": 0, "scale": 1.25}


@figure("q2-06-modes-of-water", size=(FULL, H), kind="molecule-3d",
        alt="ALT")
def f(c):
    page(c, H)
    for i, (ways, name) in enumerate(zip(WAYS, ("bend", "stretch, in step", "stretch, against each other"), strict=True)):
        x = 4.3 + 3.75 * i
        models.molecule(c, molecules.structure("structures/water.yaml"), xyz=REST, at=(x, 5.35), **VIEW)
        for (px, py, _), (wx, wy) in zip(REST, ways, strict=True):
            start = (x + 1.25 * px, 5.35 + 1.25 * py)
            k = 0.22
            if abs(wx) + abs(wy) > 1:
                c.arrow(start, (start[0] + k * wx, start[1] + k * wy), color=SHAKE, width=2.0)
        words(c, x, 3.45, name, color=SHAKE)
        words(c, x, 2.55, f"{WAVES[i]:.0f}", color=HYBRID)
        words(c, x, 1.75, str(CURVES[i]), color=MEASURED)
        words(c, x, 0.95, str(BANDS[i]), color=MEASURED)
    c.segment((0.2, 3.02), (13.2, 3.02), color=GREY, width=0.6)
    words(c, 0.2, 2.55, "computed", pos="right", color=HYBRID)
    words(c, 0.2, 1.75, "curvature", pos="right")
    words(c, 0.2, 0.95, "band", pos="right")
    words(c, 0.2, 0.3, r"all in cm$^{-1}$", pos="right", color=GREY, size="footnotesize")
