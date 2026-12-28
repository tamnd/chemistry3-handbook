"""I3, Chapter 13: the square and two catalysts in space. fig:mts-space, fig:mts-molybdenum, fig:mts-ruthenium. All places are ideal: typical distances,
no crystal."""

import math

import _i3_complex as space
from _i3 import CARBON, CHLORINE, DISC, EDGE, EMPTY, GIFT, METAL, NITROGEN, OTHER, OXYGEN, PHOSPHINE, ce, page, panel, say
from _i3_complex import FOUR, Mol, add, draw, seen, unit
from chb.figlib import FULL, figure, tint

space.HUE["R"], space.SIZE["R"] = "#64748B", 0.52
space.SIZE["C"] = 0.36
MC, CC, ACROSS = 2.05, 1.55, 2.4                                         # M to its carbon neighbours, carbon to carbon, M to the middle carbon, in angstroms


def ring():
    """The metal at the left, the three carbon atoms in the plane x = 0, and two hydrogen atoms on each, before and behind the plane."""
    h = ACROSS / 2
    y = (MC ** 2 - CC ** 2) / (4 * h)
    z = math.sqrt(MC ** 2 - (y + h) ** 2)
    m = Mol().atom("M", (0, -h, 0)).atom("C", (0, y, z), 0).atom("C", (0, h, 0), 1).atom("C", (0, y, -z), 0, 2)
    for k in (1, 2, 3):
        p = m.atoms[k][1]
        near = [m.atoms[j][1] for j in ((0, 2) if k != 2 else (1, 3))]
        out = unit(tuple(2 * p[i] - near[0][i] - near[1][i] for i in range(3)))
        for s in (1, -1):
            m.atom("H", add(add(p, (s, 0, 0), 0.89), out, 0.63), k)
    assert abs(math.dist(m.atoms[1][1], m.atoms[2][1]) - CC) < 1e-9
    return m


def sign(c, o, words, size="small"):
    say(c, o[0], o[1], words, size=size)


@figure("i3-13-ring-of-four-in-space", size=(FULL, 2.3), aspect="auto", kind="three-views",
        alt="The square of a metal M and three carbon atoms, seen from three sides. From the front it is a four-sided ring. From above the ring is one line, with a hydrogen atom on each side of "
            "every carbon atom. In a view from the corner one sees the flat ring and the hydrogen atoms on both sides of it.")
def ring_in_space(c):
    page(c, FULL, 2.3)
    k = 0.86
    for x0, title, turn, tilt, words in ((0.1, "from the front", 3, 2, "four corners in one plane"), (4.6, "from the edge", 3, 88, "carbon 3 stands below 1"),
                                         (9.1, "from the corner", 40, 24, "small balls: hydrogen")):
        panel(c, x0, 0.1, x0 + 4.26, 5.7, title)
        o = (x0 + 2.0, 3.0)
        at = draw(c, o, ring(), turn, tilt, k)
        sign(c, at[0], "M")
        for i in (1, 2, 3)[:2 if tilt > 80 else 3]:                       # from the edge, 3 stands below 1
            sign(c, at[i], str(i))
        say(c, x0 + 2.13, 0.55, words, color="mutedtext")


def molybdenum():
    """Mo with four neighbours at the corners of a tetrahedron: the carbene, the imido nitrogen and two O-R."""
    m = Mol().atom("Mo", (0, 0, 0))
    s = 1 / 3
    f = math.sqrt(8) / 3
    top, right, left, front = (0, 0, 1), (f * math.cos(math.radians(120)), f * math.sin(math.radians(120)), -s), (f * math.cos(math.radians(240)), f * math.sin(math.radians(240)), -s), (f, 0, -s)
    assert all(abs(sum(a * b for a, b in zip(p, q, strict=True)) + s) < 1e-9 for p, q in ((top, right), (left, front), (right, left)))
    m.atom("C", tuple(1.9 * u for u in top), 0)
    m.atom("H", (0, -0.95, 1.9 + 0.55), 1).atom("R", (0, 1.25, 1.9 + 0.75), 1)
    m.atom("N", tuple(1.74 * u for u in left), 0).atom("R", tuple(3.2 * u for u in left), len(m.atoms) - 1)
    for w in (right, front):
        o = tuple(1.9 * u for u in w)
        m.atom("O", o, 0)
        m.atom("R", add(o, unit(add(w, (0, 0, -0.75))), 1.45), len(m.atoms) - 1)
    return m


def leader(c, p, q, hue):
    c.segment(p, q, color=hue, width=0.9)


@figure("i3-13-molybdenum-carbene", size=(FULL, 2.75), aspect="auto", kind="molecule-3d",
        alt="A molybdenum atom with four neighbours at the corners of a tetrahedron: at the top the carbene carbon, on the left a nitrogen atom with a group R, on the right and in front two oxygen "
            "atoms with a group R each. Labels name the task of each neighbour. Beside it stands the count, 6 and 2 and 1 and 1 and 4 make 14.")
def moly(c):
    page(c, FULL, 2.75)
    at = draw(c, (5.15, 3.3), molybdenum(), 22, 14, 0.8, letters=("N", "O", "R", "H"))
    q = at[1][1] - 0.08
    leader(c, (2.2, q), (at[1][0] - 0.36, q), CARBON)
    for k, w in enumerate(("the carbene:", "the half that", "is exchanged")):
        say(c, 0.15, q + 0.42 - 0.42 * k, w, pos="right", color=CARBON)
    for k, w in enumerate(("the nitrogen:", "gives, and keeps", "two metals apart")):
        say(c, 0.15, 1.75 - 0.42 * k, w, pos="right", color=NITROGEN)
    for k, w in enumerate(("two O−R:", "they pull,", "the more,", "the faster")):
        say(c, 8.05, 2.35 - 0.42 * k, w, pos="right", color=OXYGEN)
    panel(c, 10.1, 1.5, 13.36, 6.6, "the count")
    for k, (name, n, hue) in enumerate((("Mo", 6, METAL), ("carbene", 2, CARBON), ("O−R", 1, OXYGEN), ("O−R", 1, OXYGEN), ("N−R", 4, NITROGEN))):
        y = 5.6 - 0.58 * k
        say(c, 10.4, y, name, pos="right", color=hue)
        say(c, 13.0, y, str(n), pos="left")
    c.segment((10.35, 2.93), (13.1, 2.93), color="ink", width=0.9)
    assert 6 + 2 + 1 + 1 + 4 == 14
    say(c, 13.0, 2.6, r"\textbf{14}", pos="left")
    say(c, 11.73, 1.95, "ready in the bottle", size="small", color="mutedtext")


def ruthenium(phosphines=2):
    """Ru with the carbene on top, two P opposite each other and two Cl opposite each other, a little below the plane."""
    m = Mol().atom("Ru", (0, 0, 0))
    m.atom("C", (0, 0, 1.84), 0).atom("H", (0.35, -0.85, 2.38), 1).atom("R", (-0.45, 1.15, 2.62), 1)
    for s in (1, -1):
        m.atom("Cl", (2.38 * s, 0, -0.2), 0)
    for s in (1, -1)[:phosphines]:
        m.atom("P", (0, 2.38 * s, -0.2), 0)
    return m


@figure("i3-13-ruthenium-carbene", size=(FULL, 2.6), aspect="auto", kind="molecule-3d",
        alt="A ruthenium atom with five neighbours. The carbene carbon stands at the top, two phosphorus atoms left and right, two chlorine atoms in front and behind. Opposite the carbene, below the "
            "metal, a dashed square marks the empty place. Beside it stands the count, 8 and 2 and 1 and 1 and 2 and 2 make 16.")
def ruth(c):
    page(c, FULL, 2.6)
    o = (4.6, 3.05)
    turn, tilt, k = 24, 16, 0.86
    at = draw(c, o, ruthenium(), turn, tilt, k, letters=("Cl", "P", "R", "H"))
    x, y, _ = seen((0, 0, -2.0), turn, tilt)
    x, y = o[0] + k * x, o[1] + k * y
    c.path([(x - 0.27, y - 0.27), (x + 0.27, y - 0.27), (x + 0.27, y + 0.27), (x - 0.27, y + 0.27)], color=EMPTY, width=1.6, closed=True, fill=tint(EMPTY, 0.9), dash="dashed")
    say(c, x - 0.45, y, "empty place", pos="left", color=EMPTY)
    q = at[1][1] - 0.1
    leader(c, (2.5, q), (at[1][0] - 0.36, q), CARBON)
    say(c, 2.4, q, "the carbene", pos="left", color=CARBON)
    panel(c, 9.5, 0.55, 13.0, 6.1, "the count")
    for i, (name, n, hue) in enumerate((("Ru", 8, METAL), ("carbene", 2, CARBON), ("Cl", 1, CHLORINE), ("Cl", 1, CHLORINE), ("phosphine", 2, PHOSPHINE), ("phosphine", 2, PHOSPHINE))):
        y = 5.1 - 0.56 * i
        say(c, 9.8, y, name, pos="right", color=hue)
        say(c, 12.65, y, str(n), pos="left")
    c.segment((9.75, 1.98), (12.75, 1.98), color="ink", width=0.9)
    assert 8 + 2 + 1 + 1 + 2 + 2 == 16
    say(c, 12.65, 1.62, r"\textbf{16}", pos="left")
    say(c, 11.25, 0.95, "in the bottle", size="small", color="mutedtext")
