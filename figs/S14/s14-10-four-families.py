"""S14, Chapter 10, fig:ice-four-families. The boiling points of sixteen hydrides, by the row of the periodic table."""

from _s14 import page
from _s14_10 import FAMILY, FORMULA, TINT, celsius, deg

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

STEPS = [celsius(a) < celsius(b) for g in FAMILY.values() for a, b in zip(g, g[1:], strict=False)]
assert sum(STEPS) == 9 and round(celsius("water") - celsius("hydrogen sulfide")) == 160
# Where a formula stands: the side of its point, and a shift in centimetres.
SIDE = {(14, 0): ("left", 0), (15, 0): ("left", 0), (16, 0): ("left", 0), (17, 0): ("left", 0), (14, 3): ("right", 0), (15, 3): ("right", -0.06),
        (16, 3): ("right", 0.1), (17, 3): ("right", 0), (16, 1): ("above", 0), (14, 1): ("below", 0), (16, 2): ("above", 0), (14, 2): ("below", 0),
        (15, 1): ("left", -0.06), (17, 1): ("right", -0.2), (15, 2): ("left", 0.12), (17, 2): ("right", -0.12)}


def mark(c, p, group):
    """Each family has a colour and a shape."""
    r, colour = 0.11, TINT[group]
    if group == 14:
        c.circle(p, r, color=colour, fill=colour, width=0.4)
    elif group == 15:
        c.polygon([(p[0] - r, p[1] - r), (p[0] + r, p[1] - r), (p[0] + r, p[1] + r), (p[0] - r, p[1] + r)], color=colour, fill=colour, width=0.4)
    elif group == 16:
        c.circle(p, 0.12, color=colour, fill="white", width=1.8)
    else:
        c.polygon([(p[0] - 1.25 * r, p[1] - r), (p[0] + 1.25 * r, p[1] - r), (p[0], p[1] + 1.25 * r)], color=colour, fill=colour, width=0.4)


@figure("s14-10-four-families", size=(FULL, 3.6), kind="graph",
        alt="A graph of the boiling points of sixteen molecules. The rows 2 to 5 of the periodic table go to the right. The line of carbon climbs all the way, from CH4 at -161 "
            "°C to SnH4 at -52. The lines of nitrogen, oxygen and fluorine climb from row 3 to row 5, but in row 2 they turn up: NH3 at -33, HF at 20, H2O at 100 °C.")
def families(c):
    page(c, FULL, 3.6)
    f = ph.Frame(c, (1.65, 5.75), (-200, 125), box=(1.75, 1.35, 12.9, 8.75))
    for t in range(-200, 101, 50):
        c.segment(f(1.65, t), f(5.75, t), color="light", width=0.8)
        c.text(f(1.65, t), deg(t), pos="left", size="small")
    c.path([f(1.65, 125), f(1.65, -200), f(5.75, -200)], width=1.0)
    for row in (2, 3, 4, 5):
        c.segment(f(row, -200), f(row, -195), width=0.9)
        c.text((f(row, 0)[0], 1.0), f"row {row}", size="small")
    for g, names in FAMILY.items():
        ps = [f(row, celsius(n)) for row, n in zip((2, 3, 4, 5), names, strict=True)]
        c.path(ps, color=TINT[g], width=1.5)
        for k, p in enumerate(ps):
            mark(c, p, g)
            side, up = SIDE[g, k]
            dx, dy = {"left": (-0.18, 0), "right": (0.18, 0), "above": (0, 0.33), "below": (0, -0.33)}[side]
            c.text((p[0] + dx, p[1] + dy + up), FORMULA[g][k], pos=side if dx else "center", gap=0, size="small", color=TINT[g], halo=True)
    x = 6.7
    for k, (g, words) in enumerate(((16, "oxygen, group 16"), (17, "fluorine, group 17"), (15, "nitrogen, group 15"), (14, "carbon, group 14"))):
        y = 8.45 - 0.46 * k
        c.segment((x, y), (x + 0.8, y), color=TINT[g], width=1.5)
        mark(c, (x + 0.4, y), g)
        c.text((x + 1.0, y), words, pos="right", gap=0, size="small")
    c.text((7.3, 0.4), "row of the periodic table", size="small")
