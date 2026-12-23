"""S14, Chapter 1, fig:tie-helium. The curve of two helium atoms on the scale of hydrogen: a wall and no valley to see."""

from _s14_01 import MARK, hydrogen, page, read, spline, well

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

HE = "#B45309"
_rows = read("S14/helium-pair/extract/helium-curve.csv")
helium, _ = spline([r["d_pm"] for r in _rows], [r["E_eV"] for r in _rows])
LOW = min((helium(d), d) for d in range(150, 470))
assert -0.0011 < LOW[0] < 0 and 285 <= LOW[1] <= 320 and helium(74) > 10


@figure("s14-01-helium-has-no-valley", size=(WIDE, 2.6), kind="graph",
        alt="Two curves of energy against distance on one scale. For two hydrogen atoms the curve has a valley 4.75 eV deep at 74 pm. For two helium atoms "
            "it comes along zero from the right and then goes up like a wall, to 1 eV at about 150 pm.")
def no_valley(c):
    page(c, WIDE, 2.6)
    f = ph.Frame(c, (0, 400), (-5, 3), box=(1.0, 0.75, 9.4, 5.9))
    f.axes("d", "E", "pm", "eV", xticks=(0, 100, 200, 300, 400), yticks=(-5, -4, -3, -2, -1, 0, 1, 2, 3))
    well(f, hydrogen, 28, 400)
    f.curve(helium, next(d for d in range(60, 300) if helium(d) < 3), 400, color=HE, width=1.8, dash="dashed")
    c.text(f(150, -2.6), "two hydrogen atoms", pos="right", color=MARK)
    c.text(f(150, 1.5), "two helium atoms", pos="right", color=HE)
