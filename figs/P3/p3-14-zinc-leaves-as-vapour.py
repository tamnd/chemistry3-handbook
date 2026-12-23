"""P3, Chapter 14, fig:cou-zinc-leaves-as-vapour. Zinc and carbon near their crossing, for 1 bar and for half a bar of each gas."""

from _p3_14 import (
    COLOUR,
    FULL,
    R,
    crossing,
    draw_line,
    figure,
    gibbs,
    math,
    page,
    pl,
    words,
)

H = 3.2


def zinc_half(t):
    """The line of zinc vapour of 0.5 bar; below its own boiling point the line of the liquid."""
    a, b = gibbs("ZnO", 1200), gibbs("ZnO", 1300)
    vapour = a + (b - a) * (t - 1200) / 100 + 2 * R * t * math.log(2) / 1000
    c, d = gibbs("ZnO", 1000), gibbs("ZnO", 1100)
    return max(vapour, c + (d - c) * (t - 1000) / 100)


def co_half(t):
    return gibbs("CO", t) - 2 * R * t * math.log(2) / 1000


ONE = crossing(lambda t: gibbs("ZnO", t), lambda t: gibbs("CO", t), 1150, 1300)
HALF = crossing(zinc_half, co_half, 1120, 1300)
assert abs(ONE - 1224) < 1.5
assert abs(HALF - 1177) < 1.5


@figure("p3-14-zinc-leaves-as-vapour", size=(FULL, H), kind="graph",
        alt="The lines of zinc and of carbon monoxide between 1050 and 1300 K. The full line of zinc bends up at 1180 K and crosses the full line of carbon at 1224 K. The dashed line of zinc for half a bar bends earlier, the dashed line of carbon lies lower, "
            "and these two cross at 1177 K. To the left of the crossings zinc keeps the oxygen, to the right zinc leaves as a vapour.")
def zinc(c):
    page(c, FULL, H)
    f = pl.Frame(c, (1050, 1300), (-500, -380), box=(1.6, 0.95, 9.9, 7.1))
    f.axes("T", r"\Delta G", "K", "kJ", xticks=range(1050, 1301, 50), yticks=range(-500, -379, 20), over=0.25)
    blue, ink = COLOUR["ZnO"], COLOUR["CO"]
    draw_line(c, f, "ZnO", 1050, 1300, width=2.2)
    draw_line(c, f, "CO", 1050, 1300, width=2.2)
    f.curve(zinc_half, 1050, 1300, color=blue, width=1.3, dash="dashed")
    f.curve(co_half, 1050, 1300, color=ink, width=1.3, dash="dashed")
    c.points([f(ONE, gibbs("CO", ONE)), f(HALF, co_half(HALF))], r=3.2, color="ink")
    words(c, f(ONE + 14, gibbs("CO", ONE) + 1), f"{ONE:.0f} K", pos="right")
    words(c, f(HALF - 9, co_half(HALF) - 1), f"{HALF:.0f} K", pos="left")
    words(c, f(1308, gibbs("ZnO", 1300)), "zinc, 1 bar", pos="right", colour=blue)
    words(c, f(1308, gibbs("CO", 1300) + 1), ["carbon to $\\mathrm{CO}$,", "1 bar"], pos="right", colour=ink)
    words(c, f(1308, co_half(1300)), "0.5 bar", pos="right", colour=ink)
    words(c, f(1308, zinc_half(1300) + 2), "0.5 bar", pos="right", colour=blue)
    words(c, f(1062, -395), ["left: zinc keeps", "the oxygen"], pos="right", colour="mutedtext")
