"""I3, Chapter 2, Section 5: nine clouds and their exceptions. fig:ctn-nine, fig:ctn-octet, fig:ctn-ladder, fig:ctn-weak, fig:ctn-square, fig:ctn-crowd,
fig:ctn-tungsten, fig:ctn-nickelocene, fig:ctn-check-why. The ladders are sketches and not to scale."""

import math

from _i3 import (
    BETWEEN,
    CARBON,
    EDGE,
    EMPTY,
    FLOOR,
    GIFT,
    METAL,
    SHORE,
    SOFT,
    STAR,
    bold,
    ce,
    flight,
    own,
    page,
    panel,
    say,
    sheet,
    span,
)
from _i3_cloud import NAME, cloud, lobe
from _i3_complex import Mol, draw, laid, seen
from _i3_numbers import PALLADIUM, table

from chb.figlib import FULL, figure, tint

COLOURS = "real"


@figure("i3-02-nine-clouds", size=(FULL, 2.55), aspect="auto", kind="orbital",
        alt="Nine clouds of a metal. Above the five d clouds: four clover leaves and one with two lobes and a ring. Below one round s cloud and three p clouds "
            "with two lobes each. Under each cloud two seats.")
def nine(c):
    page(c, FULL, 2.55)
    say(c, 0.15, 6.15, bold("five d"), pos="right")
    say(c, 0.15, 2.85, bold("one s"), pos="right")
    say(c, 4.4, 2.85, bold("three p"), pos="right")
    for k, name in enumerate(("xy", "xz", "yz", "x2-y2", "z2")):
        x = 1.45 + 2.62 * k
        cloud(c, (x, 5.05), name, 0.98, hue=BETWEEN, turn=32, tilt=24, axes=1.05)
        c.label((x - 0.35, 3.62), NAME[name], pos="center", gap=0)
        own(c, x + 0.45, 3.62, 2)
    for x, name in ((1.45, "s"), (5.65, "x"), (8.6, "y"), (11.55, "z")):
        cloud(c, (x, 1.65), name, 0.98, hue=FLOOR, turn=32, tilt=24, axes=1.05)
        c.label((x - 0.35, 0.3), NAME[name], pos="center", gap=0)
        own(c, x + 0.35, 0.3, 2)


@figure("i3-02-lewis-behind-the-octet", size=(FULL, 1.6), aspect="auto", kind="drawing",
        alt="Two rows of boxes. For carbon one s and three p, four boxes and eight seats. For chromium five d, one s and three p, nine boxes and 18 seats.")
def octet(c):
    page(c, FULL, 1.6)
    for y, sign, blocks, total in ((2.85, "carbon", (("s", 1, FLOOR), ("p", 3, FLOOR)), "8 seats"),
                                   (0.95, "chromium", (("d", 5, BETWEEN), ("s", 1, FLOOR), ("p", 3, FLOOR)), "18 seats")):
        say(c, 0.15, y, bold(sign), pos="right")
        x = 2.3 if len(blocks) == 3 else 2.3 + 5 * 0.82 + 0.35
        for word, n, hue in blocks:
            for k in range(n):
                p = x + 0.82 * k
                c.rounded_rect(p, y - 0.36, p + 0.76, y + 0.36, 0.05, color=hue, width=1.2, fill=tint(hue, 0.9))
                own(c, p + 0.28, y, 2, hue=hue)
            c.label((x + 0.82 * n / 2 - 0.03, y + 0.65), rf"\mathrm{{{word}}}", pos="center", gap=0)
            x += 0.82 * n + 0.35
        say(c, 11.2, y, bold(total), pos="right")


def stairs(c, x, low, gap, middle, upper=("", ""), names=True):
    """The nine lower levels and the two with a star. low is the height of the lowest, gap the way from the middle three up."""
    h = (low, low + 0.75, low + 1.45, low + 2.35)
    for y, n in zip(h[:3], (1, 3, 2), strict=True):
        flight(c, x, y, n, FLOOR, ["ud"] * n, side=0.36)
    flight(c, x, h[3], 3, BETWEEN, middle, side=0.36)
    flight(c, x, h[3] + gap, 2, STAR, upper, side=0.36)
    return h[3], h[3] + gap


@figure("i3-02-ladder-with-nine-steps", size=(FULL, 2.75), aspect="auto", kind="energy-profile",
        alt="A ladder of levels. Six low levels hold six pairs of carbon monoxide. Three levels above them hold six electrons of chromium. Then a wide gap, and "
            "above it two empty levels with a star.")
def ladder(c):
    page(c, FULL, 2.75)
    c.arrow((0.75, 0.4), (0.75, 6.5), color="ink", width=1.1)
    say(c, 0.95, 6.5, "energy", pos="right")
    x = 5.2
    mid, top = stairs(c, x, 0.75, 2.5, ["ud"] * 3)
    span(c, 7.0, mid + 0.05, top - 0.05, "wide gap", hue="ink")
    for y, words, hue in ((1.5, "six pairs from six carbon monoxide: 12", FLOOR), (mid, "six electrons of chromium: 6", BETWEEN), (top, "two levels with a star: empty", STAR)):
        say(c, 7.55, y, words, pos="right", color=hue)
    say(c, 7.55, 0.45, bold("nine full levels: 18"), pos="right")
    c.path([(7.2, 0.7), (7.35, 0.7), (7.35, 2.4), (7.2, 2.4)], color=FLOOR, width=1.1)
    for y, w in ((0.75, "s"), (1.5, "three p"), (2.2, "two d")):
        say(c, 3.7, y, w, pos="left", color="mutedtext")
    say(c, 3.7, mid, "three d", pos="left", color="mutedtext")


@figure("i3-02-weak-neighbours-small-gap", size=(FULL, 2.6), aspect="auto", kind="energy-profile",
        alt="Two ladders. Left chromium with six carbon monoxide: a wide gap, 12 + 6 = 18, the upper two levels empty. Right the ion of nickel with six water: a "
            "small gap, the upper two levels hold one electron each, 12 + 6 + 2 = 20.")
def weak(c):
    page(c, FULL, 2.6)
    for x0, name, gap, up, words in ((0.1, "Cr(CO)6", 2.15, ("", ""), "$12 + 6 = 18$"), (6.85, "[Ni(H2O)6]^2+", 0.85, ("u", "u"), "$12 + 6 + 2 = 20$")):
        panel(c, x0, 0.1, x0 + 6.5, 6.5)
        say(c, x0 + 0.25, 6.1, ce(name), pos="right")
        say(c, x0 + 6.25, 6.1, words, pos="left")
        x = x0 + 2.5
        mid, top = stairs(c, x, 0.55, gap, ["ud"] * 3, up)
        span(c, x + 1.35, mid + 0.04, top - 0.04, "", hue="ink")
        say(c, x + 1.55, (mid + top) / 2, "wide gap" if gap > 1 else "small gap", pos="right")
        say(c, x + 1.55, top + 0.12, "with a star", pos="right", color=STAR)
        say(c, x + 1.55, mid - 0.1, "between", pos="right", color=BETWEEN)
        say(c, x + 1.55, 1.3, "bonds", pos="right", color=FLOOR)


@figure("i3-02-square-has-one-high-cloud", size=(FULL, 2.55), aspect="auto", kind="orbital",
        alt="A flat square with a metal in the middle and four neighbours. Above and below the plane stands an empty cloud with two lobes. Beside it a list: four "
            "bonds 8, four full d clouds 8, one empty p cloud, total 16.")
def square(c):
    page(c, FULL, 2.55)
    o, s = (3.4, 3.3), 1.0
    wide = [(o[0] + 2.75 * u, o[1] + 0.95 * v) for u, v in ((-0.62, -1), (1, -1), (0.62, 1), (-1, 1))]
    cloud(c, (o[0], o[1]), "z", 2.35, hue=EMPTY, light=0.88, dash="dashed", core=0)
    c.polygon(wide, fill=tint(METAL, 0.86), color=SHORE, width=0.9)
    corner = [((wide[k][0] + wide[(k + 1) % 4][0]) / 2, (wide[k][1] + wide[(k + 1) % 4][1]) / 2) for k in range(4)]
    for k, p in enumerate(corner):
        c.segment(o, p, color="#7B8797", width=3.0)
    for p in corner:
        c.circle(p, 0.27, fill=tint(GIFT, 0.6), color=GIFT, width=1.0)
        say(c, p[0], p[1], "L", size="footnotesize")
    pts = _upper(o, 2.35)
    c.path([*pts, pts[0]], color=EMPTY, width=1.0, dash="dashed")
    c.circle(o, 0.36, fill="#CBD5E1", color=EDGE, width=1.0)
    say(c, o[0], o[1], "M")
    say(c, 4.55, 5.4, r"$\mathrm{p}_z$, empty", pos="right", color=EMPTY)
    c.arrow((0.35, 5.5), (0.35, 6.25), color="mutedtext", width=0.9)
    c.label((0.55, 6.1), "z", pos="right", gap=0, color="mutedtext")
    x = 7.35
    for y, names, words, n, hue in ((5.3, ("s", "x", "y", "x2-y2"), "four bonds", "8", FLOOR), (3.7, ("xy", "xz", "yz", "z2"), "four full d clouds", "8", BETWEEN),
                                    (2.1, ("z",), "nobody there", "0", EMPTY)):
        say(c, x, y, words, pos="right", color=hue)
        say(c, 13.1, y, f"${n}$", pos="left")
        c.label((x, y - 0.55), r",\ ".join(NAME[k] for k in names), pos="right", gap=0)
    c.segment((x, 1.1), (13.2, 1.1), color="ink", width=0.9)
    say(c, x, 0.7, bold("total"), pos="right")
    say(c, 13.1, 0.7, bold("16"), pos="left")


def _upper(o, s):
    return [(o[0] + s * x, o[1] + s * y) for x, y in lobe("z", (0, 0, 1), 28.0, 18.0)]


@figure("i3-02-crowd-stops-early", size=(FULL, 2.55), aspect="auto", kind="molecule-3d",
        alt="A molecule from a crystal: palladium in a straight line between two phosphorus atoms, 228.5 pm to each. The three bulky groups of the right "
            "phosphine are covered with the spheres of their hydrogen atoms, which reach over the metal.")
def crowd(c):
    page(c, FULL, 2.55)
    atoms, bonds = PALLADIUM
    n = len(atoms)
    both = [(k, p) for k, p in atoms] + [(k, tuple(-u for u in p)) for k, p in atoms[1:]]
    link = list(bonds) + [(0 if i == 0 else i + n - 1, j + n - 1) for i, j in bonds]
    p = atoms[1][1]
    mol = laid((both, link), (0, 0, 0), p, (0, 0, 1))
    keep = [k for k in range(len(mol.atoms)) if (k == 0 or k >= n) and mol.atoms[k][0] != "H"]
    new = {k: i for i, k in enumerate(keep)}
    thin = Mol([mol.atoms[k] for k in keep], [(new[i], new[j]) for i, j in mol.bonds if i in new and j in new])
    o, s, turn, tilt = (3.75, 3.25), 0.6, 12, 14
    at = draw(c, o, thin, turn, tilt, s, letters=("P",))
    balls = sorted((seen(q, turn, tilt) for k, q in mol.atoms[:n] if k == "H"), key=lambda t: t[2])
    for x, y, _ in balls:
        c.circle((o[0] + s * x, o[1] + s * y), 1.2 * s, fill=tint(CARBON, 0.84), color=SHORE, width=0.9)
    pd = at[0]
    c.circle(pd, 0.62 * s, fill=None, color=EDGE, width=1.0, dash="dashed")
    say(c, 8.75, 5.4, "Pd to P: " + bold("228.5 pm"), pos="right")
    say(c, 8.75, 4.9, "on both sides", pos="right")
    say(c, 8.75, 3.7, "left: balls and sticks,", pos="right")
    say(c, 8.75, 3.25, "without hydrogen", pos="right")
    say(c, 8.75, 2.35, "right: hydrogen atoms", pos="right")
    say(c, 8.75, 1.9, "at their usual size", pos="right")
    say(c, 8.75, 0.9, "$10 + 2 + 2 = 14$", pos="right")


@figure("i3-02-twelve-round-tungsten", size=(FULL, 2.4), aspect="auto", kind="molecule-3d",
        alt="Left tungsten with six carbon atoms at the corners of a prism, a wide triangle above and a narrower one below. Right a sheet: metal 6, six methyl "
            "groups 6, total 12.")
def tungsten(c):
    page(c, FULL, 2.4)
    mol = Mol().atom("W", (0, 0, 0))
    tri = []
    for up, lean in ((1, 47), (-1, 62)):                               # degrees from the plane: the upper triangle is the wider one, as a sketch
        a = math.radians(lean)
        tri.append([(2.15 * math.cos(a) * math.cos(math.radians(b)), 2.15 * math.cos(a) * math.sin(math.radians(b)), up * 2.15 * math.sin(a)) for b in (90, 210, 330)])
    o, s, turn, tilt = (3.6, 3.05), 1.12, 18, 24
    spot = lambda p: (o[0] + s * seen(p, turn, tilt)[0], o[1] + s * seen(p, turn, tilt)[1])
    for t in tri:
        c.polygon([spot(p) for p in t], fill=tint(CARBON, 0.86), color=SHORE, width=1.0, dash="dashed")
    for a, b in zip(*tri, strict=True):
        c.segment(spot(a), spot(b), color=SHORE, width=1.0, dash="dashed")
    for t in tri:
        for p in t:
            mol.atom("C", p, 0)
    draw(c, o, mol, turn, tilt, s, size=0.75)
    say(c, 5.75, 4.95, "wider triangle", pos="right", color="mutedtext")
    say(c, 5.75, 1.05, "narrower triangle", pos="right", color="mutedtext")
    low = sheet(c, 9.1, 4.9, ce("W(CH3)6"), (("metal, group 6", "6"), ("six methyl", "6")), w=3.9, h=0.6, total="12")
    say(c, 9.2, low - 0.4, "each small ball is one", pos="right", color="mutedtext")
    say(c, 9.2, low - 0.85, r"$\mathrm{CH_3}$ group", pos="right", color="mutedtext")


@figure("i3-02-nickelocene-has-twenty", size=(FULL, 2.5), aspect="auto", kind="energy-profile",
        alt="The five d levels of three sandwiches. The lower three are full in each. The upper two with a star are empty for iron, hold one electron for cobalt "
            "and two single electrons for nickel. Totals 18, 19, 20.")
def twenty(c):
    page(c, FULL, 2.5)
    for k, (name, metal, up, total) in enumerate((("Cp2Fe", "iron", ("", ""), "18"), ("Cp2Co", "cobalt", ("u", ""), "19"), ("Cp2Ni", "nickel", ("u", "u"), "20"))):
        x0 = 0.1 + 4.48 * k
        x = x0 + 2.15
        panel(c, x0, 0.1, x0 + 4.3, 6.25)
        say(c, x, 5.85, ce(name))
        flight(c, x, 2.35, 3, BETWEEN, ["ud"] * 3, w=0.6)
        flight(c, x, 4.35, 2, STAR, up, w=0.6)
        say(c, x, 1.75, "rings 12, these three 6" if k == 0 else "the same", color="mutedtext", size="footnotesize")
        say(c, x, 3.9, "with a star", color=STAR, size="footnotesize")
        say(c, x, 1.05, {0: "no electron above", 1: "one electron above", 2: "two single electrons"}[k])
        say(c, x, 0.5, bold(total))


@figure("i3-02-check-why-not-eighteen", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Left four complexes: the anion of platinum with three chlorine and ethene, tungsten with three carbon monoxide and two bulky phosphines, the ion of "
            "chromium with six ammonia, and the cation of zirconium with two rings and a methyl. Right four reasons in another order.")
def why(c):
    page(c, FULL, 2.0)
    say(c, 3.1, 4.75, bold("complex"))
    say(c, 10.2, 4.75, bold("reason"))
    left = ("[PtCl3(C2H4)]^-", "W(CO)3(P(C6H11)3)2", "[Cr(NH3)6]^3+", "[Cp2ZrCH3]^+")
    right = ("neighbours that only push a little", "too few electrons to begin with", "a flat square with eight d electrons", "a crowd")
    known = {r["formula"]: r["why_not_18"] for r in table("complexes.csv")}
    assert [known[f.replace("^", "")] for f in left] == ["square", "crowded", "weak", "few d electrons"], [known[f.replace("^", "")] for f in left]
    for k in range(4):
        y = 3.95 - 1.05 * k
        c.rounded_rect(0.6, y - 0.4, 5.6, y + 0.4, 0.08, color=METAL, width=1.0, fill="white")
        say(c, 3.1, y, ce(left[k]))
        c.rounded_rect(7.1, y - 0.4, 13.3, y + 0.4, 0.08, color=SHORE, width=1.0, fill=SOFT)
        say(c, 10.2, y, right[k])
        c.circle((5.85, y), 0.07, fill="ink", color="ink", width=0.5)
        c.circle((6.85, y), 0.07, fill="ink", color="ink", width=0.5)
