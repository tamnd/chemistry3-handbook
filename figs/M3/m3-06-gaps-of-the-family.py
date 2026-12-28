"""M3, Chapter 6, fig:jnc-family. Gap against the distance between neighbours for nitrides, phosphides and arsenides.

Gaps in eV near 300 K from strehlow1973 and, for GaN and InN, talwar2025. For AlN the table has 5.74 to 5.9, and we take 5.8. Distances from the cells of
wikipedialatticeconstant2026: sqrt(3)/4 of the edge for zinc blende, sqrt(3/8) of the short edge for wurtzite.
"""

from _m3_06 import (
    ANTI,
    BACK,
    CELL,
    ELECTRON,
    FULL,
    GAN,
    GAP,
    INN,
    MARK,
    SECOND,
    ev,
    figure,
    math,
    page,
    pl,
    say,
    tint,
    visible,
)

COLOURS = "real"
WZ, ZB = math.sqrt(3 / 8) * 100, math.sqrt(3) / 4 * 100                # pm for 1 angstrom of the edge
DOTS = {"AlN": (WZ * 3.112, 5.8), "GaN": (WZ * 3.189, GAN), "InN": (WZ * 3.533, INN),
        "GaP": (ZB * CELL["GaP"], GAP["GaP"]), "InP": (ZB * CELL["InP"], GAP["InP"]), "GaAs": (ZB * CELL["GaAs"], GAP["GaAs"]), "InAs": (ZB * CELL["InAs"], GAP["InAs"])}
INK = {"N": ELECTRON, "P": ANTI, "s": SECOND}
assert [round(x) for x, _ in DOTS.values()] == [191, 195, 216, 236, 254, 245, 262]


@figure("m3-06-gaps-of-the-family", size=(FULL, 3.4), kind="graph",
        alt="The gap in electronvolts against the distance between neighbours in picometres. The nitrides stand on the left: aluminium nitride at 5.8, gallium nitride at 3.4, indium nitride at 0.7. "
            "On the right are gallium phosphide at 2.2 as a square, gallium arsenide at 1.4, indium phosphide at 1.3 and indium arsenide at 0.4. A band of colours runs from 1.8 to 3.1.")
def family(c):
    page(c, FULL, 3.4)
    f = pl.Frame(c, (185, 270), (0, 6.5), box=(1.4, 1.5, 12.5, 7.6))
    for nm in range(400, 700, 4):
        a, b = f(185, ev(nm + 4)), f(270, ev(nm))
        c.polygon([(a[0], a[1]), (b[0], a[1]), (b[0], b[1] + 0.01), (a[0], b[1] + 0.01)], color=None, fill=tint(visible(nm + 2), 0.55), layer=BACK)
    f.axes(x="", y="", xticks=[190, 200, 210, 220, 230, 240, 250, 260, 270], yticks=[0, 1, 2, 3, 4, 5, 6])
    for a, b in (("AlN", "GaN"), ("GaN", "InN"), ("GaP", "InP"), ("GaP", "GaAs"), ("GaAs", "InAs")):
        c.path([tuple(f(*DOTS[a])), tuple(f(*DOTS[b]))], color="muted", width=1.1)
    for name, xy in DOTS.items():
        p, ink = f(*xy), INK[name[-1]]
        if name == "GaP":
            c.polygon([(p[0] + s * 0.13, p[1] + t * 0.13) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))], color=ink, width=1, fill=ink, layer=MARK)
        else:
            c.circle(p, 0.13, color=ink, width=1, fill=ink, layer=MARK)
        dx, dy, pos = {"AlN": (0.25, 0, "right"), "GaN": (0.25, 0.15, "right"), "InN": (0.25, 0.05, "right"), "GaP": (0.25, 0.1, "right"), "InP": (0.25, 0.1, "right"),
                       "GaAs": (-0.25, -0.1, "left"), "InAs": (0.2, 0.2, "right")}[name]
        say(c, p[0] + dx, p[1] + dy, name, pos=pos)
    say(c, f(268, 0)[0], f(0, 2.75)[1], "what an eye can see", pos="left")
    say(c, 6.9, 0.45, "distance between neighbours / pm")
    say(c, 0.3, 8.2, "gap / eV", pos="right")

