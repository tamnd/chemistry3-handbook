"""I3, Chapter 3, Section 4: one metal, two metals, three. fig:cbo-places, fig:cbo-ranges, fig:cbo-iron, fig:cbo-check-bridge.

The bands come from data/I3/carbonyl-bands, the molecule with two iron atoms from COD record 1010480 (public domain). iron-with-three-bridges is
the still picture of interactive/iron-with-three-bridges. The widths and heights of the drawn hills are ours."""

import math

from _i3 import CARBON, GIFT, METAL, OTHER, OXYGEN, SHORE, bold, ce, page, panel, say
from _i3_03 import BAND, Ruler, ball, bonds, metal
from _i3_complex import Mol, draw
from chb.figlib import FULL, figure, tint

TERMINAL, BRIDGE, CAP = "#1D4ED8", "#0F6868", "#B45309"
# Fe2(CO)9: iron, carbon and oxygen in angstroms, z along the two iron atoms
IRON = ((0, 0, 0), (0, 0, 2.461))
SHARED = (((-0.709, 1.08, 1.23), (-1.37, 2.169, 1.23)), ((-0.58, -1.155, 1.23), (-1.193, -2.272, 1.23)), ((1.29, 0.074, 1.23), (2.564, 0.102, 1.23)))
ENDS = (((0.871, -1.322, -1.007), (1.403, -2.132, -1.646)), ((0.71, 1.415, -1.007), (1.145, 2.281, -1.646)), ((-1.58, -0.093, -1.007), (-2.547, -0.149, -1.646)))


SPIN = 96                                                               # turned about the line of the iron atoms, so that one bridge is on top


def two_irons():
    """The molecule with the line of the iron atoms along y and its middle at zero."""
    cs, sn = math.cos(math.radians(SPIN)), math.sin(math.radians(SPIN))
    lay = lambda p: (p[0] * cs - p[1] * sn, p[2] - 1.2305, p[0] * sn + p[1] * cs)
    m = Mol().atom("Fe", lay(IRON[0])).atom("Fe", lay(IRON[1]), 0)
    for a, b in SHARED:
        m.atom("C", lay(a), 0, 1)
        m.atom("O", lay(b), len(m.atoms) - 1)
    for a, b in ENDS:
        for k, turn in ((0, lambda p: p), (1, lambda p: (p[0], p[1], 2.461 - p[2]))):
            m.atom("C", lay(turn(a)), k)
            m.atom("O", lay(turn(b)), len(m.atoms) - 1)
    return m


@figure("i3-03-end-bridge-and-roof", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Three panels. Terminal: one metal holds carbon, band 2018, stiffness 0.89. Bridge: two metals hold one carbon atom, band 1826, stiffness 0.73. Cap: three metals "
            "in a triangle hold one carbon atom, band 1620, stiffness 0.57. In each oxygen points away from the metals, and an arrow from each metal shows its gift.")
def places(c):
    page(c, FULL, 2.35)
    w = 4.35
    for k, (title, mu, band, share, n) in enumerate((("terminal", "one metal gives", 2018, "0.89", 3), ("bridge", r"two metals give, $\mu_2$", 1826, "0.73", 2),
                                                     ("cap", r"three metals give, $\mu_3$", 1620, "0.57", 1))):
        x0 = 0.1 + k * (w + 0.1)
        x = x0 + w / 2
        panel(c, x0, 0.12, x0 + w, 5.85, title)
        say(c, x, 5.02, mu)
        at = ((x, 1.75),), ((x - 1.0, 1.9), (x + 1.0, 1.9)), ((x - 1.05, 2.15), (x + 1.05, 2.15), (x + 0.12, 1.62))
        y = (3.0, 2.95, 3.05)[k]
        spots = at[k]
        for i, p in enumerate(spots):
            for q in spots[:i]:
                bonds(c, p, q, 1, hue="#A8B2BF", width=1.8)
        for p in spots:
            bonds(c, p, (x, y), 1, width=2.4)
        bonds(c, (x, y), (x, y + 1.25), n, gap=0.13, width=1.5)
        for p in spots:
            d = math.dist(p, (x, y))
            u = ((x - p[0]) / d, (y - p[1]) / d)
            s = -1 if p[0] < x or k == 0 else 1
            v = (0.24 * s * abs(u[1]), 0.24 * abs(u[0]) * (1 if p[0] != x else 0))
            if k == 2 and p[1] < 2:
                v = (0.24, 0.0)
            c.arrow((p[0] + 0.42 * u[0] + v[0], p[1] + 0.42 * u[1] + v[1]), (p[0] + (d - 0.22) * u[0] + v[0], p[1] + (d - 0.22) * u[1] + v[1]), color=OTHER, width=1.7)
            metal(c, p, r=0.31)
        ball(c, (x, y), 0.25, CARBON, "C")
        ball(c, (x, y + 1.25), 0.28, OXYGEN, "O")
        say(c, x, 1.02, bold(f"band {band} cm⁻¹"))
        say(c, x, 0.5, f"stiffness {share}")


@figure("i3-03-ranges-that-overlap", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="A ruler of wavenumbers from 2250 to 1590. Bars: one metal 2120 to 1850, two metals 1850 to 1700, three metals 1730 to 1620. Above them eight marks of complexes "
            "with one single metal: 2204 above all bars, 2098, 2057, 2000, 1890 and 1860 in the first bar, 1815 and 1747 in the range of the bridges.")
def ranges(c):
    page(c, FULL, 2.5)
    r = Ruler(c, 0.6, 13.0, 2250, 1590, 0.95)
    r.axis(range(2200, 1590, -100))
    for x0, x1, y, words, hue in ((2120, 1850, 2.7, "one metal", TERMINAL), (1850, 1700, 2.1, "two metals", BRIDGE), (1730, 1620, 1.5, "three metals", CAP)):
        c.rounded_rect(r.at(x0), y - 0.24, r.at(x1), y + 0.24, 0.06, color=hue, width=1.2, fill=tint(hue, 0.85))
        say(c, (r.at(x0) + r.at(x1)) / 2, y, words, size="small")
    for x in (1850, 1700):
        c.segment((r.at(x), 0.95), (r.at(x), 3.5), color=BRIDGE, width=0.8, dash="dashed")
    high = {"[Fe(CO)6]2+": 5.45, "[Mn(CO)6]+": 5.45, "Ni(CO)4": 4.95, "Cr(CO)6": 4.45, "[Co(CO)4]-": 5.45, "[V(CO)6]-": 4.95, "[Fe(CO)4]2-": 4.45, "[Ti(CO)6]2-": 3.95}
    name = {"[Fe(CO)6]2+": "[Fe(CO)6]^2+", "[Mn(CO)6]+": "[Mn(CO)6]^+", "[Co(CO)4]-": "[Co(CO)4]^-", "[V(CO)6]-": "[V(CO)6]^-", "[Fe(CO)4]2-": "[Fe(CO)4]^2-",
            "[Ti(CO)6]2-": "[Ti(CO)6]^2-"}
    c.segment((0.6, 3.5), (13.0, 3.5), color=SHORE, width=0.8)
    for k, y in high.items():
        x = r.at(BAND[k])
        odd = not 1850 < BAND[k] < 2120
        c.segment((x, 3.5), (x, y + 0.2), color=OTHER if odd else METAL, width=2.4 if odd else 1.3)
        words = ce(name.get(k, k))
        say(c, x + 0.1, y, words, pos="right", size="small", color=OTHER if odd else "ink")
    say(c, 0.6, 6.05, "complexes with one single metal; thick red lines: outside its range", pos="right", size="small")


@figure("i3-03-iron-with-three-bridges", size=(FULL, 2.45), aspect="auto", kind="molecule-3d",
        alt="The molecule with two iron atoms, drawn from a crystal. Left from the side: three carbon monoxide stand between the two iron atoms and three at each end. Right along "
            "the line of the iron atoms: the three bridges point away like the blades of a propeller.")
def iron(c):
    page(c, FULL, 2.45)
    m = two_irons()
    panel(c, 0.1, 0.12, 8.0, 6.1, "from the side")
    panel(c, 8.15, 0.12, 13.36, 6.1, "along the line of the iron atoms")
    draw(c, (4.05, 3.0), m, turn=16, tilt=10, scale=0.66)
    say(c, 4.05, 0.5, "three ends, three bridges, three ends")
    spot = draw(c, (10.75, 3.05), m, turn=89.5, tilt=0.5, scale=0.66, pale=tuple(range(8, 20)))
    top = max((spot[k] for k in (3, 5, 7)), key=lambda p: p[1])
    say(c, top[0] + 0.35, top[1] + 0.1, "bridge", pos="right", size="small")
    say(c, 10.75, 0.5, "pale: the ends", size="small")


@figure("i3-03-check-end-or-bridge", size=(FULL, 2.55), aspect="auto", kind="spectrum",
        alt="Three spectra over one ruler from 2150 to 1700. The first has one band at 1815, the second one band at 2057, the third two bands at 2018 and 1826.")
def check_bridge(c):
    page(c, FULL, 2.55)
    r = Ruler(c, 1.9, 13.0, 2150, 1700, 0.95)
    r.axis(range(2100, 1690, -100))
    for t in range(2150, 1690, -50):
        c.segment((r.at(t), 0.95), (r.at(t), 6.3), color="#E2E8F0", width=0.7)
    for y, words, hills in ((4.75, "first", [(1815, 1)]), (2.9, "second", [(2057, 1)]), (1.05, "third", [(2018, 1), (1826, 1)])):
        r.hills(hills, 1.3, y=y, half=5, hue=GIFT)
        c.segment((1.9, y), (13.0, y), color="ink", width=0.7)
        say(c, 1.7, y + 0.4, bold(words), pos="left")
        for p, _ in hills:
            say(c, r.at(p) + 0.3, y + 1.0, f"{p}", pos="right", size="small")
