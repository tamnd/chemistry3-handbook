"""P3, Chapter 12, fig:ext-solids-no-valley. Limestone under pure carbon dioxide at 1 bar: straight lines."""

from _p3_12 import GIBBS, dot, page, ph, signed, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"


def gibbs(kelvin):
    return 178.3 - 0.1606 * kelvin


CASES = ((1000, 0, "stays stone"), (1110, None, "any mixture can stay"), (1200, 1, "all turns to lime"))
assert [round(gibbs(t), 1) for t, _, _ in CASES] == [17.7, 0.0, -14.4]


@figure("p3-12-solids-have-no-valley", size=(FULL, 2.7), kind="graph",
        alt="Three straight lines over the share of the stone that has turned to lime. At 1000 K the line climbs to plus 17.7 kJ and "
            "the lowest point is the start. At 1110 K it is level. At 1200 K it falls to minus 14.4 kJ and the lowest point is the end.")
def solids(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (0, 1), (-23, 20), box=(1.4, 0.9, 7.4, 6.1))
    f.axes("\\xi", "G_\\mathrm{sys}", "mol", "kJ", xticks=(0, 0.25, 0.5, 0.75, 1), yticks=(-10, 0, 10, 20), grid=True)
    for k, (t, low, what) in enumerate(CASES):
        g = gibbs(t)
        colour = tint(GIBBS, (0.35, 0.0, 0.0)[k])
        c.segment(f(0, 0), f(1, g), color=colour, width=2.0)
        if low is not None:
            dot(c, f(low, low * g), r=0.12)
        y = f(1, g)[1]
        words(c, (8.75, y + 0.21), f"{t} K, {signed(g) if abs(g) > 0.1 else '0'} kJ/mol", pos="right", color=GIBBS)
        words(c, (8.75, y - 0.21), what, pos="right")
