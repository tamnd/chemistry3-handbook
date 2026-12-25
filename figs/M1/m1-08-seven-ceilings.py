"""M1, Chapter 8, fig:cei-seven. Seven ceiling temperatures of pure monomers on one line."""

from _m1_08 import CEILING, FULL, ONE, TWO, W, dot, figure, page, ph, words

TWICE = {"α-methylstyrene", "isobutene", "methyl methacrylate", "isoprene"}
UP = {"α-methylstyrene": 0.75, "isobutene": 1.55, "methyl methacrylate": 0.75, "styrene": 0.75, "isoprene": 1.55, "butadiene": 0.75, "ethene": 1.55}
assert sorted(CEILING.values()) == [66, 175, 198, 395, 466, 585, 610] and set(UP) == set(CEILING)


@figure("m1-08-seven-ceilings", size=(FULL, 1.8), kind="graph",
        alt="A line of temperatures from 0 to 700 degrees Celsius with seven marks. Open marks: alpha-methylstyrene 66, 2-methylpropene 175, methyl methacrylate 198, isoprene 466. Full marks: styrene 395, butadiene 585, ethene 610.")
def f(c):
    page(c, FULL, 1.8)
    y = 1.6
    g = ph.Frame(c, (0, 700), (0, 1), box=(0.6, y, W - 0.6, y + 1))
    c.arrow((0.4, y), (W - 0.2, y), color="ink", width=1.0)
    for t in range(0, 701, 100):
        x = g(t, 0)[0]
        c.segment((x, y - 0.09), (x, y + 0.09), color="ink", width=0.9)
        words(c, x, y - 0.38, str(t), "mutedtext")
    words(c, W / 2, 0.55, "ceiling temperature of the pure monomer, °C")
    for name, t in CEILING.items():
        x, h = g(t, 0)[0], y + UP[name]
        c.segment((x, y), (x, h), color="muted", width=0.7)
        twice = name in TWICE
        dot(c, (x, y), "open" if twice else "full", TWO if twice else ONE, 0.12)
        side, move = {"methyl methacrylate": ("right", -0.2), "butadiene": ("left", 0.25)}.get(name, ("center", 0))
        words(c, x + move, h + 0.55, "2-methylpropene" if name == "isobutene" else name, pos=side)
        words(c, x, h + 0.17, str(t), TWO if twice else ONE)
