"""P3, Chapter 12, fig:ext-check-which-way. Three marks on a road."""

from _p3_12 import GIBBS, RT, bottom, dot, page, ph, valley, words

from chb.figlib import WIDE, figure

COLOURS = "real"
TILT = -1.5
MARKS = (0.25, 0.75, 0.97)


def steep(x):
    import math
    return TILT + RT * math.log(x / (1 - x))


assert steep(0.25) < 0 < steep(0.75) and abs(steep(0.75)) < abs(steep(0.25)) < steep(0.97)
assert abs(valley(0.25, TILT) - valley(0.97, TILT)) < 0.05 and round(bottom(TILT), 2) == 0.65


@figure("p3-12-check-which-way", size=(WIDE, 2.3), kind="graph",
        alt="A valley over the extent of a reaction. Mark 1 is on the left, where the curve falls gently. Mark 2 is a little to the right "
            "of the lowest point. Mark 3 is close to the right end, where the curve climbs steeply. Marks 1 and 3 lie at the same height.")
def which_way(c):
    page(c, WIDE, 2.3)
    f = ph.Frame(c, (0, 1), (-2.9, 0.1), box=(1.1, 0.8, 9.3, 5.0))
    c.arrow(f(0, -2.9), f(1.04, -2.9), width=0.9)
    c.arrow(f(0, -2.9), f(0, 0.28), width=0.9)
    c.text(f(0, 0.28), "$G_\\mathrm{sys}$", pos="right", color=GIBBS, gap=4)
    c.text(f(1.04, -2.9), "$\\xi$", pos="right", gap=3)
    f.curve(lambda x: valley(x, TILT), 0, 1, color=GIBBS, width=1.8, n=400)
    for k, (x, pos) in enumerate(zip(MARKS, ("above right", "above left", "left"), strict=True)):
        dot(c, f(x, valley(x, TILT)), r=0.11)
        words(c, f(x, valley(x, TILT)), f"{k + 1}", pos=pos, gap=5)
