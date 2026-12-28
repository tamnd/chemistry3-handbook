"""I3, Chapter 7, Section 4: fig:oxa-behind, fig:oxa-hand, fig:oxa-line, fig:oxa-parts, fig:oxa-two-lines, fig:oxa-third, fig:oxa-three-ways, fig:oxa-check-way."""

import math

from _i3 import EDGE, GIFT, HYDROGEN, OXYGEN, PHOSPHINE, bold, ce, curl, page, panel, say
from _i3_07 import BACK, FRONT, IODINE, LEFT, NEW, OLD, RIGHTWARD, UP, built, data, graph, methyl, rate, rows
from _i3_complex import draw
from chb.figlib import FULL, figure, tint

DISC = "#CBD5E1"
SQUARE = (("CO", BACK), ("CO", LEFT), ("I", FRONT), ("I", RIGHTWARD))
BARRIERS = {r["complex"]: (float(r["dH_kJ_mol"]), float(r["dS_J_mol_K"])) for r in data("barriers.csv")}
PLAIN, RICH = "[Rh(CO)2I2]-", "[RhI(CO)(dppms)]"


@figure("i3-07-attack-from-behind", size=(FULL, 2.75), aspect="auto", kind="mechanism",
        alt="Three stages. A flat square of rhodium with two carbon monoxide and two iodide. Above it a methyl group, and above that iodine, all in one line. A bent arrow "
            "goes from rhodium to carbon, another from the bond to iodine. Then methyl sits on rhodium and iodide is free. At the end iodide stands below, opposite methyl.")
def behind(c):
    page(c, FULL, 2.75)
    s, view = 0.43, {"turn": 24, "tilt": 17, "letters": ("I",)}
    low = 2.75
    m = built("Rh", *SQUARE)
    z = 3.3
    m.atom("C", (0, 0, z))
    k = len(m.atoms) - 1
    for j in range(3):
        a = 2 * math.pi * j / 3 + 0.5
        m.atom("h", (1.03 * math.cos(a), 1.03 * math.sin(a), z - 0.36), k)
    m.atom("I", (0, 0, z + 2.14), k)
    at = draw(c, (2.0, low), m, scale=s, **view)
    c.arrow((at[0][0], at[0][1] + 0.3), (at[0][0], at[k][1] - 0.32), color=NEW, width=1.8)
    curl(c, (at[k][0] + 0.1, at[k][1] + 0.42), (at[-1][0] + 0.3, at[-1][1] + 0.12), -0.22, hue=NEW, width=1.6)
    say(c, at[k][0] - 0.95, at[k][1] + 0.05, ce("CH3"))
    m = methyl(built("Rh", *SQUARE), 0, UP)
    draw(c, (6.75, low), m, scale=s, **view)
    say(c, 5.75, low + 1.05, ce("CH3"))
    c.circle((8.1, 5.2), 0.27, fill=tint(IODINE, 0.62), color=IODINE, width=1.2)
    say(c, 8.1, 5.2, ce("I^-"))
    m = methyl(built("Rh", *SQUARE), 0, UP).atom("I", (0, 0, -2.7), 0)
    draw(c, (11.4, low), m, scale=s, **view)
    say(c, 10.4, low + 1.05, ce("CH3"))
    for x in (4.35, 9.05):
        c.arrow((x - 0.4, low + 0.95), (x + 0.4, low + 0.95), color="ink", width=1.6)
    for x, title, words in ((2.0, "from behind", "two partners, one line"), (6.75, "iodide is free", "five neighbours"), (11.4, "iodide arrives", "opposite to methyl")):
        say(c, x, 0.95, bold(title))
        say(c, x, 0.42, words)


def hand(c, x, y, side, spread=0.95):
    """A carbon atom with three different neighbours a, b, c that point to the side (-1 left, 1 right)."""
    for word, way, hue in (("a", 62, OXYGEN), ("b", 8, GIFT), ("c", -58, PHOSPHINE)):
        p = (x + side * spread * math.cos(math.radians(way)), y + spread * math.sin(math.radians(way)))
        c.segment((x, y), p, color=EDGE, width=2.4 if word == "b" else 1.6)
        c.circle(p, 0.23, fill=tint(hue, 0.7), color=hue, width=1.1)
        say(c, *p, word)
    c.circle((x, y), 0.23, fill="white", color=EDGE, width=1.2)
    say(c, x, y, "C")


def metal(c, x, y, word="M"):
    c.circle((x, y), 0.34, fill=DISC, color=EDGE, width=1.2)
    say(c, x, y, word)


@figure("i3-07-hand-turns-over", size=(FULL, 2.6), aspect="auto", kind="mechanism",
        alt="A carbon atom with three different neighbours a, b and c and a leaving group. If the metal comes from behind, the three neighbours turn over: 100 of 100 "
            "in acetonitrile, 4 of 100 in benzene. If the metal comes from the front, they stay: 0 of 100 in acetonitrile and 96 of 100 in benzene.")
def turned(c):
    page(c, FULL, 2.6)
    metal(c, 0.5, 3.3)
    hand(c, 2.5, 3.3, -1)
    c.segment((2.73, 3.3), (3.45, 3.3), color=EDGE, width=1.8)
    c.circle((3.7, 3.3), 0.27, fill=tint(IODINE, 0.7), color=IODINE, width=1.1)
    say(c, 3.7, 3.3, "X")
    say(c, 2.1, 1.6, bold("before"))
    for y0, title, side, words in ((3.45, "turned over", 1, ("100", "4")), (0.15, "kept", -1, ("0", "96"))):
        panel(c, 5.6, y0, 13.3, y0 + 3.0)
        y = y0 + 1.28
        say(c, 7.3, y0 + 2.66, bold(title))
        x = 7.2 if side > 0 else 7.55
        c.segment((x, y), (x - side * 0.95, y), color=NEW, width=2.2)
        metal(c, x - side * 0.95, y)
        hand(c, x, y, side)
        say(c, 11.05, y0 + 2.66, "of 100 molecules")
        for k, (solvent, n) in enumerate((("acetonitrile", words[0]), ("benzene", words[1]))):
            v = y0 + 1.85 - 0.75 * k
            say(c, 9.35, v, solvent, pos="right")
            say(c, 12.85, v, bold(n), pos="left")
        c.arrow((4.3, 3.3 + side * 0.25), (5.45, y0 + 1.28), color="ink", width=1.4)


@figure("i3-07-rate-against-iodomethane", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="The observed constant against the concentration of iodomethane. Six points at 0.4, 0.8, 1.2, 1.6, 2.4 and 3.2 mole per litre lie on a straight line "
            "through zero. A second line far below belongs to the ion with two carbon monoxide and two iodide.")
def line(c):
    page(c, FULL, 2.75)
    X, Y = graph(c, (1.5, 1.25, 9.4, 6.3), (0, 3.6), (0, 40), (0, 1, 2, 3), (0, 10, 20, 30, 40), "iodomethane in mol/L", "observed constant in 10⁻⁴ per second")
    pts = [(float(r["iodomethane_mol_L"]), float(r["k_observed_1e-4_per_s"])) for r in data("points.csv")]
    slope = sum(x * y for x, y in pts) / sum(x * x for x, _ in pts)
    c.segment((X(0), Y(0)), (X(3.45), Y(3.45 * slope)), color=NEW, width=1.5)
    c.segment((X(0), Y(0)), (X(3.45), Y(3.45 * 0.271)), color=OLD, width=1.5, dash="dashed")
    for x, y in pts:
        c.circle((X(x), Y(y)), 0.1, fill=NEW, color=NEW, width=1)
    say(c, 9.65, Y(36.5), ce("[RhI(CO)(dppms)]"), pos="right", color=NEW)
    say(c, 9.65, Y(32), "six points, read from", pos="right")
    say(c, 9.65, Y(28.3), "a small picture", pos="right")
    say(c, 9.65, Y(5.0), ce("[Rh(CO)2I2]^-"), pos="right", color=OLD)
    say(c, 9.65, Y(0.9), "from its constant", pos="right")


@figure("i3-07-disorder-that-is-lost", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="Three bars in two parts, energy and entropy, in kilojoules per mole. Hydrogen on the iridium complex at 25 degrees: 42 and 15.8. Iodomethane on the rhodium "
            "ion at 25 degrees: 50 and 49.2. The same at 185 degrees: 50 and 75.6.")
def parts(c):
    page(c, FULL, 2.2)
    x0, s = 4.6, 0.062
    for v in (0, 25, 50, 75, 100, 125):
        c.segment((x0 + s * v, 0.95), (x0 + s * v, 4.75), color="light", width=0.7)
        say(c, x0 + s * v, 0.65, f"${v}$")
    say(c, x0 + s * 62.5, 0.2, "kJ/mol")
    say(c, x0 + 1.55, 5.2, "the part with energy", color=EDGE)
    say(c, x0 + 5.6, 5.2, "the part with entropy", color=NEW)
    for k, (name, dh, ds, t) in enumerate(((ce("H2") + ", 25 °C", 42, -53, 298.15), (ce("CH3I") + ", 25 °C", 50, -165, 298.15), (ce("CH3I") + ", 185 °C", 50, -165, 458.15))):
        y = 4.1 - 1.2 * k
        part = -ds * t / 1000
        say(c, x0 - 0.25, y, name, pos="left")
        c.rounded_rect(x0, y - 0.32, x0 + s * dh, y + 0.32, 0.02, fill=tint(OLD, 0.6), color=OLD, width=0.9)
        c.rounded_rect(x0 + s * dh, y - 0.32, x0 + s * (dh + part), y + 0.32, 0.02, fill=tint(NEW, 0.6), color=NEW, width=0.9)
        say(c, x0 + s * dh / 2, y, f"${dh}$")
        say(c, x0 + s * (dh + part / 2), y, f"${part:.1f}$")
        say(c, x0 + s * (dh + part) + 0.15, y, bold(f"{100 * part / (dh + part):.0f} \\%"), pos="right", color=NEW)


@figure("i3-07-eyring-line-of-two", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="Two falling lines on a scale of powers of ten against the temperature from 185 down to 10 degrees. Each is full between 10 and 35 degrees and dashed above. "
            "The line of the complex with dppms lies higher. The gap is 33 times at 25 degrees and 9 times at 185 degrees.")
def lines(c):
    page(c, FULL, 2.95)
    X, Y = graph(c, (1.7, 1.25, 9.6, 6.75), (-3.62, -2.1), (-6, 0), (), (-6, -5, -4, -3, -2, -1, 0), "temperature in °C", "rate constant in L/(mol s)", fy="10^{{{:g}}}")
    for t in (10, 35, 75, 125, 185):
        x = X(-1000 / (t + 273.15))
        c.segment((x, 1.25), (x, 1.16), color="ink", width=0.8)
        say(c, x, 0.91, f"${t}$")
    for key, hue, word, up in ((RICH, NEW, ce("[RhI(CO)(dppms)]"), -0.3), (PLAIN, OLD, ce("[Rh(CO)2I2]^-"), -1.75)):
        dh, ds = BARRIERS[key]
        path = lambda a, b: [(X(-1000 / t), Y(math.log10(rate(dh, ds, t)))) for t in (a + (b - a) * j / 24 for j in range(25))]
        c.path(path(308.15, 458.15), color=hue, width=1.5, dash="dashed")
        c.path(path(283.15, 308.15), color=hue, width=2.6)
        for t in (298.15, 458.15):
            c.circle((X(-1000 / t), Y(math.log10(rate(dh, ds, t)))), 0.09, fill=hue, color=hue, width=1)
        say(c, 9.85, Y(up), word, pos="right", color=hue)
    for t, y in ((298.15, 0.2), (458.15, 0.0)):
        k = [math.log10(rate(*BARRIERS[key], t)) for key in (PLAIN, RICH)]
        times = 10 ** (k[1] - k[0])
        u = X(-1000 / t)
        c.segment((u, Y(k[0]) + 0.13), (u, Y(k[1]) - 0.13), color="ink", width=0.8)
        say(c, u + 0.14, Y(sum(k) / 2) + y, rf"$\times\,{times:.0f}$", pos="right")
    say(c, 9.85, Y(-3.6), "full: measured here", pos="right")
    say(c, 9.85, Y(-4.3), "dashed: carried on", pos="right")


@figure("i3-07-third-path-single-electrons", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A wheel with two stations. A phenyl radical meets platinum with two phosphines and gives a platinum complex with a single electron. This one takes bromine from "
            "bromobenzene, gives the product and a new phenyl radical, which goes round again.")
def third(c):
    page(c, FULL, 2.7)
    a, b = (2.2, 3.45), (9.3, 3.45)
    c.rounded_rect(a[0] - 0.75, a[1] - 0.45, a[0] + 0.75, a[1] + 0.45, 0.2, fill=tint(HYDROGEN, 0.86), color=HYDROGEN, width=1.2)
    say(c, *a, r"$\mathrm{Ph}\,\bullet$")
    c.rounded_rect(b[0] - 1.75, b[1] - 0.45, b[0] + 1.75, b[1] + 0.45, 0.2, fill=tint(HYDROGEN, 0.86), color=HYDROGEN, width=1.2)
    say(c, *b, r"$[\mathrm{Pt}(\mathrm{PPh_3})_2\mathrm{Ph}]\,\bullet$")
    curl(c, (2.5, 4.05), (8.7, 4.05), 0.62, width=1.8)
    curl(c, (8.7, 2.85), (2.5, 2.85), 0.62, width=1.8)
    say(c, 3.4, 5.95, ce("Pt(PPh3)2") + " comes")
    curl(c, (3.5, 5.65), (4.8, 4.75), -0.1, hue=NEW)
    say(c, 9.75, 1.05, ce("PhBr") + " comes")
    curl(c, (9.0, 1.3), (7.35, 2.2), 0.08, hue=NEW)
    say(c, 2.7, 0.6, ce("Pt(PPh3)2PhBr") + " leaves")
    curl(c, (4.6, 2.15), (3.2, 0.95), -0.1, hue=NEW)
    say(c, 5.75, 3.45, "round again")


@figure("i3-07-three-ways-in", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A table with three ways. In a triangle: hydrogen, side by side, solvent matters little, the hand of a carbon is kept. From behind: iodomethane, often opposite, "
            "solvent matters, the hand turns over. With single electrons: some halides, any place, a chain, the hand is lost.")
def ways(c):
    page(c, FULL, 2.6)
    rows(c, 0.1, 6.4, (3.35, 3.3, 3.3, 3.3), [
        ["", bold("in a triangle"), bold("from behind"), bold("single electrons")],
        ["typical partner", ce("H2") + ", C−H", ce("CH3-I"), "some halides"],
        ["the two ends stand", "side by side", "often opposite", "no rule"],
        ["hand of a carbon", "kept", "turned over", "lost"],
        ["solvent with a dipole", "little effect", "often faster", "often little"],
        ["entropy", "minus", "large minus", "no simple value"],
        ["rate law", "first order in both", "first order in both", "that of a chain"],
        ["free electrons on the way", "no", "no", "yes"]], h=0.76, aligns="lccc")


@figure("i3-07-check-which-way-in", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="A table of three made-up cases. A: hand turned over, sixty times faster in a solvent with a dipole, ends opposite. B: hand kept, 1.2 times, side by side. "
            "C: half and half, 1.1 times, both places, and a trace of a radical catcher stops it. The way is to be filled in.")
def which(c):
    page(c, FULL, 1.95)
    rows(c, 0.1, 4.75, (1.2, 2.7, 2.7, 2.4, 2.1, 2.15), [
        ["case", "hand of carbon", "polar solvent", "two ends", "catcher", "way"],
        ["A", "turned over", "60 times faster", "opposite", "no effect", "_"], ["B", "kept", "1.2 times faster", "side by side", "no effect", "_"],
        ["C", "half and half", "1.1 times faster", "both places", "stops it", "_"]], h=0.82, aligns="cccccc")
    say(c, 0.2, 0.75, "Made up for this question. The catcher is a trace of something that holds on to radicals.", pos="right")
