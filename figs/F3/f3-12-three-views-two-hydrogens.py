"""F3, Chapter 12, fig:awt-three-views-two-hydrogens. Two glasses, the heavy atoms in a million, and the two atomic weights."""

from _f3_12 import HEAVY, JUICE, LIGHT, WATER, scatter_dots, share, tumbler, weight

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COUNT = {"juice": round(1e6 * share(16.2)), "tap": round(1e6 * share(-16.8))}
assert COUNT == {"juice": 158, "tap": 153}


@figure("f3-12-three-views-two-hydrogens", size=(FULL, 2.45), panels=3, cols=3, kind="three-views",
        alt="Three pictures. What you see: a glass of orange juice and a glass of water. What the particles do: two "
            "squares, each for a million hydrogen atoms, with 158 and 153 dots for the heavy ones; they look the same. "
            "What the symbols say: on a line of atomic weights the juice has 1.0079843 and the tap water 1.0079791, far apart "
            "compared with their uncertainty.")
def three_views_two_hydrogens(cs):
    see, crowd, says = ch.three_views(*cs)
    for x, colour, name in ((2.6, JUICE, "juice"), (7.4, WATER, "tap water")):
        tumbler(see, x, 2.6, 3.4, 4.6, colour)
        see.text((x, 1.7), name, pos="center")
    for y, key, seed in ((4.75, "juice", 5), (0.35, "tap", 11)):
        crowd.polygon([(0.4, y), (4.6, y), (4.6, y + 4.1), (0.4, y + 4.1)], fill="white", color="muted", width=0.6)
        for a, b in scatter_dots(COUNT[key], seed, 0.045):
            crowd.point((0.4 + 4.2 * a, y + 4.1 * b), color=HEAVY, r=0.75)
        crowd.text((5.0, y + 2.9), "juice" if key == "juice" else "tap water", pos="right", gap=0)
        crowd.text((5.0, y + 2.0), f"{COUNT[key]} heavy", pos="right", gap=0, color=HEAVY)
        crowd.text((5.0, y + 1.1), "in a million", pos="right", gap=0)

    def y(a):
        return 0.9 + 0.95e6 * (a - 1.0079780)
    says.arrow((2.6, 0.7), (2.6, 9.1), width=0.8)
    says.label((3.1, 8.75), r"A_\mathrm{r}(\mathrm{H})", pos="right", gap=0)
    for d, name, ink in ((16.2, "juice", HEAVY), (-16.8, "tap water", LIGHT)):
        a, u = weight(d), 2.7e-7
        for v in (a - u, a + u):
            says.segment((2.25, y(v)), (2.95, y(v)), color=ink, width=0.9)
        says.point((2.6, y(a)), color=ink, r=1.5)
        says.text((3.3, y(a) + 0.42), f"{a:.7f}", pos="right", gap=0, color=ink)
        says.text((3.3, y(a) - 0.42), name, pos="right", gap=0, color=ink)
