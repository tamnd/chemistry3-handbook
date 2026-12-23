"""O1, Chapter 5, fig:trn-butane-curve. The energy of butane against the turn angle of its middle bond: the curve of the
prices, and the curve measured in the gas. A model and a circle stand beside it, at the angle of the marked point."""

from _o1_05 import BOTH, BUTANE, COLD, DEAR, GAUCHE, TOP, butane_prices, chain, circle, measured, page, turn_axes

from chb.figlib import FULL, figure, models, molecules

COLOURS = "real"
H = 2.75
MARK = 300
x, y = measured("butane")
assert abs(y.max() - 16.56) < 0.02 and abs(butane_prices(120) - TOP) < 1e-6 and abs(butane_prices(60) - GAUCHE) < 1e-6
assert abs(butane_prices(0) - BOTH) < 1e-6


@figure("o1-05-butane-curve-turning", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="Energy against the turn angle of the middle bond of butane, from 0 to 360 degrees. The curve through the textbook values is 19 "
            "kilojoules per mole at 0 degrees, 3.8 at 60, 16 at 120, 0 at 180, 16 at 240 and 3.8 at 300. Points of the curve fitted to the "
            "gas follow it a little lower: 16.6, 2.8 and 15.2. A mark stands in the valley at 300 degrees, and beside the "
            "curve are the model and the circle for this angle.")
def butane_curve(c):
    page(c, FULL, H)
    f = turn_axes(c, (1.25, 1.35, 9.3, 6.0), 20, (0, 5, 10, 15, 20))
    f.curve(butane_prices, color=COLD)
    for a, e in [*zip(x, y, strict=True), *zip(360 - x, y, strict=True)]:
        if a % 15 < 0.1 and 0 <= a <= 360:
            c.circle(f(a, e), 0.055, color="ink", fill="white", width=0.8)
    c.point(f(MARK, butane_prices(MARK)), color=DEAR, r=3.4)
    c.segment((9.75, 6.3), (10.35, 6.3), color=COLD, width=1.6)
    c.text((10.5, 6.3), "textbook values", pos="right", gap=0, color=COLD)
    c.circle((10.05, 5.78), 0.055, color="ink", fill="white", width=0.8)
    c.text((10.5, 5.78), "fitted to the gas", pos="right", gap=0)
    xyz = chain([MARK - 360.0])
    models.molecule(c, molecules.structure("structures/butane.yaml"), -20, 15, 0.42, (11.55, 4.15), xyz=xyz - xyz[:4].mean(0))
    c.fixed = 0
    circle(c, (11.55, 1.75), *BUTANE, MARK, r=0.4, reach=0.9)
