"""P7, Chapter 6, fig:ent-four-cells-four-bars. Heat of the reaction and most work of four cells."""

from _p7 import STRUT, page
from _p7_06 import CELLS, bar, graph, say

from chb.figlib import FULL, figure, tint

NAMES = {"silver": "silver chloride", "copper": "copper, zinc", "hydrogen": "hydrogen, oxygen", "lead": "lead"}
SHARE = {k: round(100 * v.g / v.h) for k, v in CELLS.items()}
assert list(SHARE.values()) == [54, 97, 83, 103]


@figure("p7-06-four-cells-four-bars", size=(FULL, 2.9), kind="graph",
        alt="Four pairs of bars in kilojoules for one mole of electrons: heat of the reaction and most work. Silver chloride 40 and 21, copper and zinc 109 and 106, hydrogen and oxygen 143 and 119, "
            "lead 180 and 186.")
def pairs(c):
    page(c, FULL, 2.9)
    f = graph(c, (0, 4), (0, 200), (1.5, 0.95, 13.1, 6.2), (), (0, 50, 100, 150, 200), "", "kJ for one mole of electrons", up=0.45, grid=False)
    for k, (key, v) in enumerate(CELLS.items()):
        for x, y, ink in ((0.16, -v.h / v.z, "ink"), (0.5, -v.g / v.z, "accent")):
            p, q = f(k + x, 0), f(k + x + 0.32, y)
            bar(c, p[0], p[1], q[0], q[1], ink, tint(ink, 0.75 if ink == "ink" else 0.35))
            say(c, ((p[0] + q[0]) / 2, q[1]), f"{y:.0f}", pos="above", gap=2, color=ink)
        c.text((f(k + 0.5, 0)[0], 0.5), STRUT + NAMES[key])
    bar(c, 1.95, 5.75, 2.35, 6.05, "ink", tint("ink", 0.75))
    say(c, (2.35, 5.9), "heat of the reaction", gap=4)
    bar(c, 1.95, 5.2, 2.35, 5.5, "accent", tint("accent", 0.35))
    say(c, (2.35, 5.35), "most work", gap=4, color="accent")
