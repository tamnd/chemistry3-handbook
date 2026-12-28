"""I3, Chapter 9, Section 3: zinc between two carbon groups and the years from Frankland to Schlenk. fig:slk-zinc-line, fig:slk-empty-clouds,
fig:slk-tetrahedron, fig:slk-frankland, fig:slk-check-line."""

import math

from _i3 import CARBON, DISC, EDGE, EMPTY, FLOOR, GIFT, METAL, OXYGEN, SHORE, bold, ce, flight, page, say
from _i3_09 import words
from _i3_cloud import cloud
from _i3_complex import Mol, draw
from chb.figlib import FULL, figure, tint


def methyls(metal="Zn", far=1.93, lift=0.0, turn=0.0):
    """A metal at zero with two methyl groups along y. lift bends both bonds down by so many degrees."""
    m = Mol().atom(metal, (0, 0, 0))
    b = math.radians(lift)
    for s in (-1, 1):
        way = (0.0, s * math.cos(b), -math.sin(b))
        across = (0.0, s * math.sin(b), math.cos(b))
        m.atom("C", tuple(far * u for u in way), 0)
        n = len(m.atoms) - 1
        for a in (90, 210, 330):
            g = math.radians(a + turn + (0 if s > 0 else 60))
            m.atom("H", tuple((far + 0.37) * u + 1.02 * (math.cos(g) * (1.0, 0, 0)[k] + math.sin(g) * across[k]) for k, u in enumerate(way)), n)
    return m


@figure("i3-09-zinc-line", size=(FULL, 1.75), aspect="auto", kind="molecule-3d",
        alt="Dimethylzinc: a zinc atom in the middle, a methyl group on the left and one on the right, all on one line. Each bond is 193.0 pm long, and the angle is "
            "180 degrees.")
def line(c):
    page(c, FULL, 1.75)
    o, k = (6.75, 2.75), 1.25
    draw(c, o, methyls(), 12, 10, k, letters=("Zn", "C"), size=0.95, stick=3.4)
    for s in (-1, 1):
        a, b = sorted((o[0] + 0.05 * s, o[0] + s * 1.93 * k * math.cos(math.radians(12))))
        c.arrow(((a + b) / 2, 1.0), (b, 1.0), color="ink", width=0.9)
        c.arrow(((a + b) / 2, 1.0), (a, 1.0), color="ink", width=0.9)
        say(c, (a + b) / 2, 0.6, "193.0 pm")
    c.arc(o, 0.92, 8, 172, color=METAL, width=1.0)
    say(c, o[0], 4.05, "180 degrees")


@figure("i3-09-two-empty-clouds", size=(FULL, 2.75), aspect="auto", kind="energy-profile",
        alt="On the left a line of carbon, zinc and carbon with two empty p clouds, one upright and one that points to the reader. On the right levels: five full d "
            "levels far below, two levels with the pairs of the bonds, and two empty p levels above.")
def empty(c):
    page(c, FULL, 2.75)
    o = (3.1, 3.7)
    cloud(c, o, "z", 1.75, EMPTY, 24, 14, dash="dashed")
    cloud(c, o, "x", 1.75, EMPTY, 24, 14, dash="dashed")
    draw(c, o, methyls(), 24, 14, 1.0, letters=("Zn", "C"), size=0.85, stick=3.4)
    words(c, o[0], 0.95, ("two empty p clouds,", "both across the line"), step=0.45)
    c.arrow((6.75, 0.6), (6.75, 6.3), color="ink", width=1.0)
    say(c, 6.95, 6.35, "energy", pos="right", color="mutedtext")
    for y, n, hue, held, text in ((5.4, 2, EMPTY, (), ("two p clouds,", "empty")), (3.15, 2, FLOOR, ("ud", "ud"), ("two bonds,", "two pairs")),
                                  (1.0, 5, METAL, ("ud",) * 5, ("d shell,", "ten electrons"))):
        flight(c, 8.75, y, n, hue, list(held), w=0.5)
        words(c, 10.7, y + 0.2, text, step=0.42, pos="right")


def guests(shape):
    """Zinc with two carbon atoms and shape - 2 oxygen atoms, all at ideal places."""
    m = Mol().atom("Zn", (0, 0, 0))
    if shape == 2:
        ways = (("C", 180, 0), ("C", 0, 0))
    elif shape == 3:
        ways = (("C", 210, 0), ("C", 330, 0), ("O", 90, 0))
    if shape < 4:
        for k, a, _ in ways:
            b = math.radians(a)
            m.atom(k, (0, 1.95 * math.cos(b), 1.95 * math.sin(b)), 0)
        return m
    h, w = 1.95 / math.sqrt(3), 1.95 * math.sqrt(2 / 3)
    m.atom("C", (0, -w, -h), 0).atom("C", (0, w, -h), 0).atom("O", (-w, 0, h), 0).atom("O", (w, 0, h), 0)
    return m


@figure("i3-09-line-becomes-tetrahedron", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="Three steps. First carbon, zinc and carbon on a line, with 14 electrons. Then one oxygen atom comes from above, and the three neighbours stand in a flat "
            "triangle, 16 electrons. Then a second oxygen atom, and four neighbours stand at the corners of a tetrahedron, 18 electrons.")
def bend(c):
    page(c, FULL, 2.3)
    for k, (shape, count, angle) in enumerate(((2, 14, "180"), (3, 16, "120"), (4, 18, "109.5"))):
        x = 2.05 + 4.7 * k
        m = guests(shape)
        at = draw(c, (x, 3.5), m, 38 if shape == 4 else 0, 14 if shape == 4 else 0, 0.8, letters=("Zn", "C", "O") if shape == 4 else ("Zn",), size=0.95, stick=3.4)
        for (kind, _), p in zip(m.atoms, at, strict=True):              # in a flat drawing the balls lie on their sticks
            if shape < 4 and kind != "Zn":
                hue = CARBON if kind == "C" else OXYGEN
                c.circle(p, 0.27, fill=tint(hue, 0.62), color=hue, width=1.1)
                c.label(p, rf"\mathrm{{{kind}}}", pos="center", gap=0, size="small", tick=True)
        say(c, x, 1.15, f"{count} electrons")
        say(c, x, 0.6, f"{angle} degrees", color="mutedtext")
        if k < 2:
            c.arrow((x + 1.95, 3.1), (x + 2.75, 3.1), color="ink", width=1.4)
            say(c, x + 2.35, 3.5, "+ O", color=OXYGEN)


YEARS = ((1849, 1849, ("1849", "Frankland: metals that", "keep a carbon group"), 1), (1852, 1852, ("1852", "each atom binds a", "limited number"), -1),
         (1900, 1900, ("1900", "Grignard: magnesium", "in ether"), 1), (1912, 1912, ("1912", "Nobel Prize", "for Grignard"), -1),
         (1929, 1929, ("1929", "the two Schlenks: what", "is in the solution"), 1))


@figure("i3-09-frankland-1849", size=(FULL, 2.05), aspect="auto", kind="story",
        alt="A line of years from 1845 to 1935. 1849 Frankland finds metals that keep a carbon group. 1852 he writes that each atom binds a limited number of "
            "partners. 1900 Grignard's magnesium in ether. 1912 the Nobel Prize for Grignard. 1929 the two Schlenks on what is in the solution.")
def years(c):
    page(c, FULL, 2.05)
    at = lambda year: 1.3 + (year - 1845) * 10.9 / 90
    y = 2.6
    c.arrow((0.4, y), (13.1, y), color=EDGE, width=1.6)
    for year in range(1850, 1931, 10):
        c.segment((at(year), y - 0.08), (at(year), y + 0.08), color=SHORE, width=1.0)
    for _, year, text, side in YEARS:
        x = at(year)
        c.circle((x, y), 0.12, fill=GIFT, color=GIFT, width=1.0)
        c.segment((x, y + 0.12 * side), (x, y + 0.5 * side), color=SHORE, width=1.0)
        top = y + 1.75 if side > 0 else y - 0.8
        x = max(x, 2.05)
        x = min(x, 11.4)
        words(c, x, top, (bold(text[0]), *text[1:]), step=0.44)


@figure("i3-09-check-why-a-line", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="Three flat drawings: beryllium with two methyl groups, boron with three and tin with four.")
def why(c):
    page(c, FULL, 1.75)
    for k, (metal, ways, formula) in enumerate((("Be", (180, 0), "Be(CH3)2"), ("B", (90, 210, 330), "B(CH3)3"), ("Sn", (0, 90, 180, 270), "Sn(CH3)4"))):
        x, y = 2.3 + 4.45 * k, 2.5 if metal != "B" else 2.3
        for a in ways:
            b = math.radians(a)
            p = (x + 1.35 * math.cos(b), y + 1.12 * math.sin(b))
            c.segment((x, y), p, color="#7B8797", width=2.0)
            c.rounded_rect(p[0] - 0.42, p[1] - 0.24, p[0] + 0.42, p[1] + 0.24, 0.1, color=None, fill="white")
            say(c, *p, ce("CH3"))
        c.circle((x, y), 0.32, fill=DISC, color=EDGE, width=1.1)
        c.label((x, y), rf"\mathrm{{{metal}}}", pos="center", gap=0, tick=True)
        say(c, x, 0.4, ce(formula), color="mutedtext")
