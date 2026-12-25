"""I2, Chapter 7, fig:hmp-stretch. The five levels of a copper ion against the stretch, from charges alone."""

from _i2_04 import AXIAL, RING, energies
from _i2_07 import AIMS, BETWEEN, frame, np, page, say
from chb.figlib import FULL, figure


@figure("i2-07-stretch-the-octahedron", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="A computed graph. Along the axis the stretch of the two long distances from 0 to 15 percent. The upper two levels start together at 0.6 and come apart, one rises to 1.7 and one falls to minus 0.3. The lower three start at minus 0.4: "
            "two fall to minus 0.8, one rises to 0.2.")
def stretch(c):
    page(c, FULL, 3.1)
    g = frame(c, (0, 15), (-1.0, 1.9), (1.4, 1.3, 9.6, 7.0))
    for y in (-0.5, 0, 0.5, 1.0, 1.5):
        c.segment(g(0, y), g(15, y), color="light", width=0.6)
    g.axes("", "", xticks=(0, 3, 6, 9, 12, 15), yticks=(-1, -0.5, 0, 0.5, 1, 1.5), over=0.0, grid=False)
    s = np.linspace(0, 15, 31)
    levels = [energies([tuple((1 - v / 200) * u for u in p) for p in RING] + [tuple((1 + v / 100) * u for u in p) for p in AXIAL]) for v in s]
    for name, tex, hue, words in (("x2-y2", "x^2-y^2", AIMS, "aims at the four that come near"), ("z2", "z^2", AIMS, "aims at the two that go away"), ("xy", "xy", BETWEEN, "lies among the four"),
                                  ("xz", "xz,\\ yz", BETWEEN, "look past all six")):
        c.path([g(v, e[name]) for v, e in zip(s, levels, strict=True)], color=hue, width=2.2)
        y = g(15, levels[-1][name])[1]
        c.label((9.75, y + 0.2), rf"\mathrm{{d}}_{{{tex}}}", pos="right", gap=0, color=hue)
        say(c, 9.75, y - 0.28, words, pos="right", small=True)
    say(c, 0.1, 7.45, "height in gaps, about the mean", pos="right", hue="muted")
    say(c, 5.5, 0.35, "how much farther the two are, in percent", hue="muted")
