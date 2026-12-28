"""I3, Chapter 6, the opening and Sections 1 and 2: the band of three carbon monoxide as a report on the fourth neighbour. fig:tol-opening, fig:tol-ruler,
fig:tol-handles, fig:tol-travels, fig:tol-check-order, fig:tol-sum, fig:tol-groups, fig:tol-molybdenum, fig:tol-check-cannot."""

from _i3 import (
    CARBON,
    EDGE,
    GIFT,
    METAL,
    OTHER,
    OXYGEN,
    PHOSPHINE,
    SHORE,
    SOFT,
    bold,
    ce,
    curl,
    page,
    say,
    span,
)
from _i3_cloud import cloud
from _i3_complex import draw
from _i3_phosphines import TEP, drop, name, on_nickel, table
from chb.figlib import FULL, figure, tint

COLOURS = "real"
RICH, POOR = GIFT, OTHER                                              # a metal with many electrons to share, a metal with few
TEN = ("PF3", "PCl3", "P(C6F5)3", "P(OPh)3", "PH3", "P(OMe)3", "PPh3", "PMe3", "PEt3", "PtBu3")


@figure("i3-06-opening-fourth-neighbour", size=(FULL, 3.0), aspect="auto", kind="structure",
        alt="Three molecules side by side. Each has a nickel atom with three carbon monoxide below and one phosphine above: with three fluorine atoms, with three "
            "benzene rings and with three branched carbon groups. Below them the band: 2111, 2069 and 2056.")
def opening(c):
    page(c, FULL, 3.0)
    for x, which, spin in ((2.2, "PF3", 20), (6.75, "PPh3", 0), (11.2, "PtBu3", 60)):
        draw(c, (x, 3.45), on_nickel(which, spin=spin), -38, 16, 0.5, letters=("F",))
        say(c, x, 1.12, name(which))
        say(c, x, 0.5, bold(f"{TEP[which]:.0f}") + r"\ cm$^{-1}$", color=OXYGEN)
    say(c, 0.1, 7.3, "The phosphine changes.", pos="right", color=PHOSPHINE)
    say(c, 13.3, 7.3, "The three CO below stay the same three CO.", pos="left", color=OXYGEN)


def ruler(c, X, y, a, b, step=10, every=2):
    c.segment((X(a), y), (X(b), y), color="ink", width=1.2)
    for k, v in enumerate(range(b, a - 1, -step)):
        c.segment((X(v), y - 0.08), (X(v), y + 0.08), color="ink", width=0.9)
        if k % every == 0:
            say(c, X(v), y - 0.34, str(v), size="footnotesize")


@figure("i3-06-ruler-of-ten-phosphines", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="A ruler of bands from 2120 on the left to 2050 on the right with ten phosphines. From left to right: with three fluorine 2111, three chlorine 2097, "
            "pentafluorophenyl 2091, phenoxy 2085, hydrogen 2083, methoxy 2080, phenyl 2069, methyl 2064, ethyl 2062, tert-butyl 2056.")
def ten(c):
    page(c, FULL, 2.3)
    X = lambda v: 0.6 + (2120 - v) * 12.2 / 70
    y = 2.7
    ruler(c, X, y, 2050, 2120)
    for k, p in enumerate(TEN):
        up = k % 2 == 0
        far = {"PF3": 0.9, "P(C6F5)3": 0.9, "PH3": 1.6, "PPh3": 0.9, "PEt3": 1.5, "PCl3": 0.9, "P(OPh)3": 1.5, "P(OMe)3": 0.9, "PMe3": 0.9, "PtBu3": 1.5}[p]
        x, end = X(TEP[p]), y + far if up else y - far
        c.segment((x, y + (0.12 if up else -0.5)), (x, end - (0.1 if up else -0.1)), color=PHOSPHINE, width=0.9)
        c.circle((x, y), 0.1, fill=PHOSPHINE, color=PHOSPHINE)
        say(c, x, end + (0.55 if up else -0.2), name(p))
        say(c, x, end + (0.15 if up else -0.6), f"{TEP[p]:.0f}", color=OXYGEN, size="footnotesize")
    c.arrow((9.4, 5.45), (13.1, 5.45), color=RICH, width=1.3)
    say(c, 9.25, 5.45, "richer metal, softer CO", pos="left", color=RICH)
    say(c, 0.1, 0.22, r"$\tilde\nu$ in cm$^{-1}$ for the highest band of Ni(CO)$_3$L", pos="right", size="footnotesize", color="mutedtext")


@figure("i3-06-phosphine-has-two-handles", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="A phosphine in the middle, with its pair pointing down to a metal and three groups above. Left the first handle: how much the pair gives. Right the second "
            "handle: how much room the groups take.")
def handles(c):
    page(c, FULL, 2.2)
    o = (6.7, 2.35)
    drop(c, o, -90, 1.4, 0.95, fill=tint(PHOSPHINE, 0.7), color=PHOSPHINE, width=1.0)
    for d in (-0.13, 0.13):
        c.circle((o[0] + d, o[1] - 0.98), 0.07, fill=PHOSPHINE, color=PHOSPHINE)
    for x, y in ((-1.25, 1.15), (0.1, 1.75), (1.35, 1.05)):
        c.segment(o, (o[0] + x, o[1] + y), color=EDGE, width=2.0)
        c.circle((o[0] + x, o[1] + y), 0.55, fill=tint(CARBON, 0.75), color=CARBON, width=1.1)
        c.label((o[0] + x, o[1] + y), r"\mathrm{R}", pos="center", gap=0)
    c.circle(o, 0.36, fill=tint(PHOSPHINE, 0.62), color=PHOSPHINE, width=1.2)
    c.label(o, r"\mathrm{P}", pos="center", gap=0)
    c.circle((o[0], 0.4), 0.38, fill="#CBD5E1", color=EDGE, width=1.0)
    c.label((o[0], 0.4), r"\mathrm{M}", pos="center", gap=0)
    say(c, 0.1, 4.9, bold("Handle 1: the pair"), pos="right", color=GIFT)
    say(c, 0.1, 4.35, "R decides how willingly", pos="right")
    say(c, 0.1, 3.9, "the pair is shared.", pos="right")
    say(c, 0.1, 3.3, "The metal feels it, and a CO", pos="right")
    say(c, 0.1, 2.85, "far away reports it.", pos="right")
    curl(c, (3.9, 2.55), (o[0] - 0.5, 1.3), -0.35, GIFT)
    say(c, 9.3, 4.9, bold("Handle 2: the room"), pos="right", color=OTHER)
    say(c, 9.3, 4.35, "R decides how much of", pos="right")
    say(c, 9.3, 3.9, "the metal is covered.", pos="right")
    say(c, 9.3, 3.3, "Other neighbours feel it,", pos="right")
    say(c, 9.3, 2.85, "or they have to leave.", pos="right")
    span(c, 8.95, 2.85, 4.65, hue=OTHER)


@figure("i3-06-how-the-report-travels", size=(FULL, 2.55), aspect="auto", kind="orbital",
        alt="Two rows of three stations. Above, a strong giver: the metal has much to share, much goes into the empty cloud of carbon monoxide, the spring is soft and the band "
            "is low. Below, a weak giver: little of all this, and the band is high.")
def travels(c):
    page(c, FULL, 2.55)
    for x, w in ((1.6, "phosphine"), (5.0, "metal"), (8.45, "empty clouds of CO"), (11.95, "band")):
        say(c, x, 6.15, bold(w))
    for y, p, size, light, hue, words, cm in ((4.4, "PtBu3", 0.95, 0.35, RICH, "gives much", 2056), (1.65, "PF3", 0.62, 0.75, POOR, "gives little", 2111)):
        c.rounded_rect(0.05, y - 1.25, 13.35, y + 1.35, 0.12, color=SHORE, width=0.9, fill=SOFT)
        say(c, 1.6, y + 0.35, name(p))
        say(c, 1.6, y - 0.3, words, color=hue)
        c.arrow((2.85, y), (3.65, y), color=hue, width=2.6 if hue == RICH else 0.9)
        cloud(c, (5.0, y), "yz", 1.15, hue=METAL, light=light, turn=0, tilt=0)
        c.arrow((6.3, y), (7.05, y), color=hue, width=2.6 if hue == RICH else 0.9)
        a, b = 7.95, 9.1                                               # carbon and oxygen
        for q, s in ((a, 1.0), (b, 0.72)):
            for up in (1, -1):
                sign = up if q == a else -up
                drop(c, (q, y), 90 * up, 1.1 * s, s * size, fill=tint(OXYGEN, light) if sign > 0 else "white", color=OXYGEN, width=1.0)
        c.segment((a, y), (b, y), color=EDGE, width=1.6)
        for q, w in ((a, "C"), (b, "O")):
            c.circle((q, y), 0.19, fill="white", color=EDGE, width=0.9)
            c.label((q, y), rf"\mathrm{{{w}}}", pos="center", gap=0, size="scriptsize", tick=True)
        c.arrow((9.95, y), (10.7, y), color=hue, width=2.6 if hue == RICH else 0.9)
        say(c, 11.95, y + 0.35, bold(str(cm)) + r"\ cm$^{-1}$", color=OXYGEN)
        say(c, 11.95, y - 0.3, "soft spring" if hue == RICH else "stiff spring")


@figure("i3-06-check-order-three", size=(FULL, 1.45), aspect="auto", kind="graph",
        alt="A ruler from 2100 to 2050 with three marks A, B and C at 2097, 2073 and 2056, and three cards with the groups on phosphorus: three cyclohexyl groups, three "
            "chlorine, two phenyl and one hydrogen.")
def order(c):
    page(c, FULL, 1.45)
    X = lambda v: 0.8 + (2100 - v) * 11.8 / 50
    ruler(c, X, 2.35, 2050, 2100, 5)
    for w, v in (("A", 2097.0), ("B", 2073.3), ("C", 2056.4)):
        c.circle((X(v), 2.35), 0.1, fill=PHOSPHINE, color=PHOSPHINE)
        say(c, X(v), 2.85, bold(w))
    for x, p in ((3.0, "PCy3"), (6.7, "PCl3"), (10.4, "PHPh2")):
        c.rounded_rect(x - 1.2, 0.25, x + 1.2, 1.1, 0.1, color=PHOSPHINE, width=1.0, fill="white")
        say(c, x, 0.67, name(p))


@figure("i3-06-sum-of-two-effects", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Two pairs of bars that start at one line. In the first, the pair gives much and lowers the band, and the phosphine takes little and raises it a bit. In the second, "
            "the pair gives less and the phosphine takes nothing. Both end at the same height. A sketch.")
def two_effects(c):
    page(c, FULL, 2.3)
    top, mid = 4.6, 2.35
    c.segment((0.4, top), (13.2, top), color=SHORE, width=0.9, dash="dashed")
    say(c, 13.3, top + 0.28, "where the band would stand if the phosphine did nothing", pos="left", size="footnotesize", color="mutedtext")
    for x, title, down, up in ((0.7, "phosphine 1", 3.4, 1.15), (7.2, "phosphine 2", 2.25, 0.0)):
        say(c, x + 2.6, 5.4, bold(title))
        c.polygon([(x, top), (x + 1.3, top), (x + 1.3, top - down), (x, top - down)], fill=tint(GIFT, 0.55), color=GIFT, width=1.0)
        say(c, x + 0.65, top - down - 0.3, "gives", color=GIFT)
        if up:
            c.polygon([(x + 1.8, top - down), (x + 3.1, top - down), (x + 3.1, top - down + up), (x + 1.8, top - down + up)], fill=tint(OTHER, 0.55),
                      color=OTHER, width=1.0)
            say(c, x + 2.45, top - down - 0.3, "takes", color=OTHER)
        else:
            c.segment((x + 1.8, mid), (x + 3.1, mid), color=OTHER, width=1.6)
            say(c, x + 2.45, mid - 0.3, "nothing", color=OTHER)
        c.segment((x + 3.45, mid), (x + 5.4, mid), color=OXYGEN, width=2.4)
        c.arrow((x + 4.4, top), (x + 4.4, mid + 0.08), color=OXYGEN, width=1.2)
        say(c, x + 4.45, mid - 0.32, "what you read", color=OXYGEN)
    say(c, 6.7, 0.35, "One number, and two ways to come to it. The heights are a sketch and no data.")


@figure("i3-06-groups-add-up", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="A graph of the parameter against the number of phenyl groups on phosphorus. The points: none 2083.2, two 2073.3, three 2068.9. They lie near a falling line. At one "
            "phenyl group the line has an open circle at 2078.")
def groups(c):
    page(c, FULL, 2.35)
    X, Y = lambda n: 3.0 + 2.6 * n, lambda v: 1.0 + (v - 2066) * 4.2 / 20
    c.arrow((X(-0.4), Y(2066)), (X(3.6), Y(2066)), color="ink", width=1.0)
    c.arrow((X(-0.4), Y(2066)), (X(-0.4), Y(2088)), color="ink", width=1.0)
    for v in range(2070, 2087, 5):
        c.segment((X(-0.4), Y(v)), (X(3.4), Y(v)), color="light", width=0.6)
        say(c, X(-0.4) - 0.15, Y(v), str(v), pos="left", size="footnotesize")
    for n, w in enumerate((r"\mathrm{PH_3}", r"\mathrm{PH_2Ph}", r"\mathrm{PHPh_2}", r"\mathrm{PPh_3}")):
        c.segment((X(n), Y(2066) - 0.07), (X(n), Y(2066)), color="ink", width=0.9)
        say(c, X(n), Y(2066) - 0.32, f"${w}$")
    c.segment((X(0), Y(2083.2)), (X(3), Y(2068.9)), color=GIFT, width=1.3)
    for n, v in ((0, 2083.2), (2, 2073.3), (3, 2068.9)):
        c.circle((X(n), Y(v)), 0.11, fill=PHOSPHINE, color=PHOSPHINE)
        say(c, X(n) + 0.2, Y(v) + 0.33, f"{v}", pos="right", color=PHOSPHINE)
    v = 2083.2 - 14.3 / 3
    c.circle((X(1), Y(v)), 0.13, fill="white", color=GIFT, width=1.4)
    say(c, X(1) + 0.2, Y(v) + 0.33, "your forecast", pos="right", color=GIFT)
    say(c, X(-0.4) + 0.15, Y(2087.3), r"parameter in cm$^{-1}$", pos="right")
    say(c, X(3.6), 0.2, "phenyl groups on phosphorus: 0, 1, 2, 3", pos="left", size="footnotesize", color="mutedtext")


@figure("i3-06-seven-molybdenum", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Seven molybdenum complexes with three carbon monoxide and three other neighbours. For each the two bands and between them the mean. From phosphorus trifluoride to "
            "pyridine the mean falls from 2067 to 1793, and the gap between the bands grows from 35 to 142.")
def seven(c):
    page(c, FULL, 2.75)
    X, Y = lambda k: 2.35 + 1.62 * k, lambda v: 1.0 + (v - 1720) * 5.0 / 400
    c.arrow((1.5, Y(1720)), (13.3, Y(1720)), color="ink", width=1.0)
    c.arrow((1.5, Y(1720)), (1.5, Y(2150)), color="ink", width=1.0)
    for v in range(1750, 2101, 50):
        c.segment((1.5, Y(v)), (13.0, Y(v)), color="light", width=0.6)
        if v % 100 == 0:
            say(c, 1.35, Y(v), str(v), pos="left", size="footnotesize")
    short = {"P(OMe)3": name("P(OMe)3"), "CH3CN": ce("CH3CN"), "pyridine": "pyridine", "dien": "dien"}
    rows = table("pressed.csv")
    for k, r in enumerate(rows):
        a, b, m = (float(r[w]) for w in ("upper", "lower", "mean"))
        c.segment((X(k), Y(b)), (X(k), Y(a)), color=SHORE, width=5.0)
        for v in (a, b):
            c.segment((X(k) - 0.3, Y(v)), (X(k) + 0.3, Y(v)), color=OXYGEN, width=2.0)
        c.circle((X(k), Y(m)), 0.1, fill=GIFT, color="white", width=0.8)
        say(c, X(k) + 0.36, (Y(a) + Y(b)) / 2, r["gap"], pos="right", size="footnotesize")
        say(c, X(k), Y(1720) - 0.35, short.get(r["ligand"], name(r["ligand"])), size="" if r["ligand"] != "pyridine" else "footnotesize")
    c.path([(X(k), Y(float(r["mean"]))) for k, r in enumerate(rows)], color=GIFT, width=1.0, dash="dashed")
    say(c, 1.65, Y(2140), r"bands in cm$^{-1}$", pos="right")
    say(c, 13.3, Y(2140), "red: the two bands. blue: their mean. beside: the gap", pos="left", size="footnotesize", color="mutedtext")


@figure("i3-06-check-what-it-cannot-say", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Five statements numbered 1 to 5 about a phosphine whose band stands at 2069, each with an empty box for yes or no.")
def cannot(c):
    page(c, FULL, 1.75)
    say(c, 0.2, 4.1, "A phosphine L gives a band at 2069 in Ni(CO)$_3$L. Does this number alone tell you that ...", pos="right")
    for k, w in enumerate(("the metal beside L is richer than beside PF$_3$?", "L gives a pair and takes nothing back?", "L is larger than PF$_3$?",
                           "in a crowded complex L stays on the metal?", "three L on molybdenum lower its bands more than three PF$_3$?")):
        y = 3.4 - 0.7 * k
        c.rounded_rect(0.3, y - 0.24, 0.78, y + 0.24, 0.05, color=EDGE, width=1.1, fill="white")
        say(c, 1.0, y, f"{k + 1}. ... {w}", pos="right")

