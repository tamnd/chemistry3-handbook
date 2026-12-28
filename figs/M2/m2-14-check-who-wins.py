"""M2, Chapter 14, fig:flp-check-wins. Three forms of a made-up solid, and which of them is lowest at which temperature."""

from _m2_14 import BOND, COLD, FULL, HOT, figure, page, pl, say

LINES = {"A": (10.0, -0.4, COLD), "B": (12.4, -1.2, HOT), "C": (12.7, -0.62, BOND)}


def g(name, x):
    a, b, _ = LINES[name]
    return a + b * x


assert abs(g("A", 3) - g("B", 3)) < 1e-9 and all(min(g("A", x / 10), g("B", x / 10)) < g("C", x / 10) - 0.4 for x in range(71))


@figure("m2-14-check-who-wins", size=(FULL, 2.4), kind="graph",
        alt="The Gibbs energies of three forms A, B and C of one solid against the temperature from 0 to 700 kelvin. A is lowest up to 300 kelvin, B is lowest above. C runs above the lower of "
            "the two everywhere.")
def wins(c):
    page(c, FULL, 2.4)
    f = pl.Frame(c, (0, 7), (3.6, 13), box=(2.3, 1.2, 10.4, 5.6))
    f.axes(x="", y="", xticks=list(range(8)), xticklabels=[str(100 * k) for k in range(8)], yticks=[], grid=False)
    for name, (_, _, ink) in LINES.items():
        c.path([f(0, g(name, 0)), f(7, g(name, 7))], color=ink, width=2.2)
        say(c, 10.6, f(0, g(name, 7))[1], name, pos="right", color=ink)
    for k in (1, 2, 3, 4, 5, 6):
        c.segment(f(k, 3.6), f(k, 13), color="muted", width=0.5, dash="dashed")
    say(c, 2.0, 5.4, "Gibbs", "energy", pos="left")
    say(c, 6.35, 0.35, "temperature in K")
