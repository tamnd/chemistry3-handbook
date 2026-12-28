"""M3, Chapter 14, fig:las-second-index. Modulus against the energy behind one litre, with the line of a bent pole through steel (map-of-solids, embodied-energy)."""

from _m3_14 import FULL, INK, METAL, NAME, SOLID, WOOD, H, figure, page, says, words
from _propmap import guide, paper

SIDE = {"St": (-0.2, 0.32, "left"), "Al": (0.2, 0.0, "right"), "Ti": (0.0, 0.36, "center"), "Mg": (0.2, 0.0, "right"), "Pi": (0.0, 0.36, "center"), "CF": (0.1, 0.36, "right")}


@figure("m3-14-second-index-on-a-map", size=(FULL, 3.3), kind="graph",
        alt="A map with powers of ten. Across: energy behind one litre, from 1 to 10,000 megajoules. Up: modulus from 1 to 1000 gigapascals. A line with the slope 2 goes through steel. Pine stands far to the left of it. Carbon fibre, aluminium, magnesium and titanium stand to the right of it.")
def index_map(c):
    page(c, FULL, 3.3)
    at = paper(c, (1.6, 1.4, 12.4, 7.3), (1, 10000), (1, 1000), "energy behind one litre, in MJ", "modulus in GPa")
    x = {k: SOLID[k]["rho"] * H[k] for k in H}
    assert [round(x[k]) for k in ("St", "Al", "Ti")] == [158, 420, 3114]
    guide(c, at, 2, (x["St"], SOLID["St"]["E"]), METAL, 1.8)
    for k in H:
        p = at(x[k], SOLID[k]["E"])
        c.circle(p, 0.11, color="white", width=0.5, fill=INK[k])
        dx, dy, pos = SIDE[k]
        words(c, p[0] + dx, p[1] + dy, f"{NAME[k]} {k}" if k != "CF" else "carbon fibre CF", pos=pos, gap=0, colour=INK[k])
    c.path([(5.75, 3.2), (4.35, 3.9)], arrow="->", color=WOOD, width=2.0)
    words(c, 3.1, 2.4, ["a smaller bill", "than steel"], colour=WOOD, line=0.42)
    words(c, 9.4, 2.2, ["a larger bill", "than steel"], colour="mutedtext", line=0.42)
    says(c, 13.2, 0.2, "computed; the line is a model of a bent pole")
