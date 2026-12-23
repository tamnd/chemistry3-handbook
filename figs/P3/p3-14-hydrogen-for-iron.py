"""P3, Chapter 14, fig:cou-hydrogen-for-iron. Hydrogen and carbon monoxide as partners for the last oxygen of iron."""

from _p3_14 import (
    COLOUR,
    FULL,
    UP,
    burning_co,
    crossing,
    draw_line,
    figure,
    gibbs,
    needs,
    page,
    pl,
    words,
)

H = 3.4
WATER = COLOUR["H2O(g)"]


def steam(t):
    return gibbs("H2O(g)", t)


MEET = crossing(steam, burning_co, 900, 1300)
assert abs(MEET - 1113) < 1.5


@figure("p3-14-hydrogen-for-iron", size=(FULL, H), kind="graph",
        alt="Left: lines for 1 mole of oxygen from 700 to 1400 K. Burning carbon monoxide rises faster than burning hydrogen, and they cross at 1113 K. The line of wüstite lies below both on the right side. Right: the share of the gas that wüstite needs. "
            "For carbon monoxide it climbs from 33 to 72 per cent, for hydrogen it falls from 83 to 56 per cent, and they cross at 1113 K near 64 per cent.")
def hydrogen(c):
    page(c, FULL, H)
    f = pl.Frame(c, (700, 1400), (-460, -320), box=(1.3, 1.6, 6.0, 7.5))
    f.axes("T", r"\Delta G^\circ", "K", "kJ", xticks=(700, 900, 1100, 1300), yticks=range(-460, -319, 20), over=0.2)
    f.curve(steam, 700, 1400, color=WATER, width=2.0)
    f.curve(burning_co, 700, 1400, color=UP, width=2.0)
    draw_line(c, f, "Fe0.947O", 700, 1400, width=2.0, dash="dashed")
    c.points([f(MEET, steam(MEET))], r=3, color="ink")
    g = pl.Frame(c, (700, 1400), (0, 100), box=(7.9, 1.6, 12.4, 7.5))
    g.axes("T", r"\mathrm{share\ needed}", "K", "\\%", xticks=(700, 900, 1100, 1300), yticks=range(0, 101, 20), over=0.2)
    g.curve(lambda t: 100 * needs(steam, t), 700, 1400, color=WATER, width=2.0)
    g.curve(lambda t: 100 * needs(burning_co, t), 700, 1400, color=UP, width=2.0)
    c.points([g(MEET, 100 * needs(steam, MEET))], r=3, color="ink")
    words(c, g(MEET, 50), f"{MEET:.0f} K")
    words(c, g(760, 91), "$\\mathrm{H_2}$", pos="right", colour=WATER)
    words(c, g(760, 28), "$\\mathrm{CO}$", pos="right", colour=UP)
    for x, text, colour, dash in ((0.6, r"$\ce{2H2 + O2 -> 2H2O}$", WATER, "solid"), (5.2, r"$\ce{2CO + O2 -> 2CO2}$", UP, "solid"), (9.9, "iron to wüstite", COLOUR["Fe0.947O"], "dashed")):
        c.segment((x, 0.4), (x + 0.6, 0.4), color=colour, width=2.0, dash=dash)
        words(c, (x + 0.65, 0.4), text, pos="right", colour=colour, size="footnotesize")
