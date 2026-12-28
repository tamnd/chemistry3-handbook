"""I3, Chapter 9, Section 4: what is in the solution of a Grignard reagent. fig:slk-crystal, fig:slk-solution, fig:slk-two-equilibria, fig:slk-share,
fig:slk-chance, fig:slk-one-signal, fig:slk-counted, fig:slk-same-product, fig:slk-check-solvent."""

import csv
import math
import random
from pathlib import Path

from _i3 import CARBON, CHLORINE, DISC, EDGE, GIFT, METAL, OTHER, OXYGEN, SHORE, SOFT, bold, ce, page, say
from _i3_09 import ball, magnesium, pair, share, words
from _i3_complex import Mol, draw
from chb.figlib import FULL, figure, tint

DATA = Path(__file__).resolve().parents[2] / "data" / "I3" / "metal-carbon-bonds" / "extract" / "association.csv"


@figure("i3-09-magnesium-in-a-crystal", size=(FULL, 2.2), aspect="auto", kind="structure",
        alt="On the left one magnesium atom with four neighbours at the corners of a tetrahedron: a carbon group, a bromine atom and two oxygen atoms. On the right "
            "two magnesium atoms with two bromine atoms between them, and on each a carbon group and an oxygen atom.")
def crystal(c):
    page(c, FULL, 2.2)
    h, w = 1 / math.sqrt(3), math.sqrt(2 / 3)
    one = Mol().atom("Mg", (0, 0, 0))
    for kind, far, way in (("C", 2.15, (0, -w, -h)), ("Br", 2.45, (0, w, -h)), ("O", 2.05, (-w, 0, h)), ("O", 2.05, (w, 0, h))):
        one.atom(kind, tuple(far * u for u in way), 0)
    draw(c, (3.1, 3.35), one, 38, 14, 0.75, letters=("Mg", "C", "Br", "O"), size=0.92, stick=3.2)
    two = Mol().atom("Mg", (0, -1.75, 0)).atom("Mg", (0, 1.75, 0))
    for s in (-1, 1):
        two.atom("Br", (0, 0, 1.75 * s), 0, 1)
    for k, s in enumerate((-1, 1)):
        for kind, far, side in (("C", 2.15, s), ("O", 2.05, -s)):
            two.atom(kind, (far * 0.8165 * side, s * (1.75 + far * 0.577), 0), k)
    draw(c, (9.7, 3.2), two, 8, 34, 0.68, letters=("Mg", "C", "Br", "O"), size=0.92, stick=3.2)
    say(c, 3.1, 0.5, "one unit, two ethers")
    say(c, 9.7, 0.5, "two units, two bridges")


@figure("i3-09-label-against-solution", size=(FULL, 2.7), aspect="auto", kind="particles",
        alt="On the left a flask with twelve equal particles R, magnesium, X. On the right a flask with four such particles, two with two groups R, two with two X and "
            "two pairs with halogen bridges.")
def solution(c):
    page(c, FULL, 2.7)
    for x, title in ((0.15, "as the label says"), (6.95, "as in a solution")):
        c.rounded_rect(x, 0.95, x + 6.4, 6.7, 0.25, color=SHORE, width=1.1, fill=tint(GIFT, 0.94))
        say(c, x + 3.2, 0.45, title)
    tilt = (8, -14, 22, -30, 12, 35, -8, 18, -22, 28, -12, 5)
    for k in range(12):
        magnesium(c, 1.25 + 2.1 * (k % 3), 6.0 - 1.4 * (k // 3), "RX" if k % 2 else "XR", tilt[k], far=0.55, r=0.17, big=0.25)
    small = {"far": 0.55, "r": 0.17, "big": 0.25}
    for x, y, g, a in ((8.05, 6.05, "RX", 10), (10.3, 5.95, "RR", -16), (12.3, 5.9, "XR", 25), (8.1, 4.55, "XX", -28), (12.35, 4.1, "RX", 65), (8.0, 2.95, "XR", 12),
                       (12.3, 2.75, "RR", -30), (11.7, 1.45, "XX", 6)):
        magnesium(c, x, y, g, a, **small)
    pair(c, 10.25, 4.1, 18, 0.92, r=0.17, big=0.25)
    pair(c, 8.5, 1.75, -10, 0.92, r=0.17, big=0.25)


@figure("i3-09-two-equilibria", size=(FULL, 2.15), aspect="auto", kind="mechanism",
        alt="Above, two particles RMgX on the left, arrows in both directions, and one R2Mg and one MgX2 on the right. Below, two particles RMgX on the left and one "
            "pair with two halogen bridges on the right.")
def two_equilibria(c):
    page(c, FULL, 2.15)
    for y in (4.15, 1.55):
        magnesium(c, 1.4, y, "RX", 0)
        say(c, 2.75, y, "+")
        magnesium(c, 4.1, y, "RX", 0)
        c.arrow((5.5, y + 0.09), (7.1, y + 0.09), color="ink", width=1.2)
        c.arrow((7.1, y - 0.09), (5.5, y - 0.09), color="ink", width=1.2)
    magnesium(c, 8.6, 4.15, "RR", 0)
    say(c, 9.95, 4.15, "+")
    magnesium(c, 11.3, 4.15, "XX", 0)
    pair(c, 9.95, 1.55, 0)
    say(c, 6.3, 4.95, "groups change places", color="mutedtext")
    say(c, 6.3, 2.35, "two join", color="mutedtext")
    say(c, 6.75, 3.3, "two particles on both sides", color=METAL)
    say(c, 6.75, 0.45, "two particles become one", color=METAL)


@figure("i3-09-share-against-constant", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A falling curve of the share of RMgX in percent against the constant K from 0.0001 to 100. Dots: 91 percent at 0.0025, 83 at 0.01, 50 at 0.25 and 20 at "
            "4.")
def against(c):
    page(c, FULL, 2.6)
    x = lambda k: 1.6 + (math.log10(k) + 4) * 11.0 / 6
    y = lambda s: 1.3 + 4.6 * s
    for p in range(0, 101, 25):
        c.segment((x(1e-4), y(p / 100)), (x(100), y(p / 100)), color="light", width=0.8)
        say(c, x(1e-4) - 0.15, y(p / 100), str(p), pos="left", size="small")
    c.segment((x(1e-4), y(0)), (x(100), y(0)), color="ink", width=1.0)
    c.segment((x(1e-4), y(0)), (x(1e-4), y(1.05)), color="ink", width=1.0)
    for e, t in zip(range(-4, 3), ("0.0001", "0.001", "0.01", "0.1", "1", "10", "100"), strict=True):
        c.segment((x(10**e), y(0)), (x(10**e), y(0) - 0.1), color="ink", width=1.0)
        say(c, x(10**e), y(0) - 0.4, t, size="small")
    c.path([(x(10 ** (-4 + 6 * k / 120)), y(share(10 ** (-4 + 6 * k / 120)))) for k in range(121)], color=GIFT, width=2.0)
    for k, t in ((0.0025, "0.0025: 91 %"), (0.01, "0.01: 83 %"), (0.25, "0.25: 50 %"), (4, "4: 20 %")):
        c.circle((x(k), y(share(k))), 0.1, fill=GIFT, color=GIFT, width=1.0)
        say(c, x(k) + 0.18, y(share(k)) + 0.27, t.replace("%", r"\%"), pos="right", size="small")
    say(c, 0.2, 6.35, r"share of $\mathrm{RMgX}$, percent", pos="right")
    say(c, 7.1, 0.3, "$K$")


@figure("i3-09-chance-gives-one-quarter", size=(FULL, 2.75), aspect="auto", kind="particles",
        alt="Twenty magnesium atoms, each with two groups that a computer dealt by chance. Below, three bars for the mean of many deals: 10.3 with R and X, 4.9 with "
            "two R and 4.9 with two X.")
def chance(c):
    page(c, FULL, 2.75)
    heap = ["R", "X"] * 20
    deal = random.Random(12)
    deal.shuffle(heap)
    got = ["".join(sorted(heap[2 * k:2 * k + 2])) for k in range(20)]
    for k, g in enumerate(got):
        magnesium(c, 1.3 + 2.72 * (k % 5), 6.45 - 0.78 * (k // 5), g, 0, far=0.62, r=0.18, big=0.26)
    n = [got.count(g) for g in ("RX", "RR", "XX")]
    say(c, 6.75, 3.4, rf"simulated, one deal: {n[0]} with R and X, {n[1]} with two R, {n[2]} with two X")
    mean = (400 / 39, 190 / 39, 190 / 39)
    for k, (t, m) in enumerate(zip(("R and X", "two R", "two X"), mean, strict=True)):
        y = 2.4 - 0.6 * k
        say(c, 2.6, y, t, pos="left")
        c.rounded_rect(2.8, y - 0.2, 2.8 + 0.85 * m, y + 0.2, 0.04, color=METAL, width=0.9, fill=tint(METAL if not k else CARBON if k == 1 else CHLORINE, 0.6))
        say(c, 2.95 + 0.85 * m, y, f"{m:.1f}", pos="right")
    say(c, 6.75, 0.45, "mean of all deals: 10.3 of 20", color="mutedtext")


def two_sites(rate, apart, own_rate, x):
    """The absorption of two equal places that are apart (in hertz) and exchange with rate, at x from their middle."""
    w = 2 * math.pi
    a, b = complex(own_rate + rate, w * (x - apart / 2)), complex(own_rate + rate, w * (x + apart / 2))
    return (0.5 * (a + b + 2 * rate) / (a * b - rate * rate)).real


@figure("i3-09-one-signal-for-three", size=(FULL, 2.15), aspect="auto", kind="spectrum",
        alt="Two computed spectra. In the cold two narrow signals stand side by side, one for each kind of particle. In the warm there is one signal at the mean place.")
def signal(c):
    page(c, FULL, 2.15)
    for x0, title, rate, notes in ((0.5, "cold: slow exchange", 4.0, True), (7.3, "warm: fast exchange", 20000.0, False)):
        f = [two_sites(rate, 100, 10, -150 + 300 * k / 300) for k in range(301)]
        top = max(f)
        c.path([(x0 + 5.7 * k / 300, 1.35 + 2.6 * v / top) for k, v in enumerate(f)], color=GIFT, width=1.6)
        c.segment((x0, 1.25), (x0 + 5.7, 1.25), color="ink", width=1.0)
        say(c, x0 + 2.85, 0.75, "place of the signal", size="small", color="mutedtext")
        say(c, x0 + 2.85, 0.25, title)
        if notes:
            say(c, x0 + 2.85 - 0.95, 4.35, ce("RMgX"))
            say(c, x0 + 2.85 + 0.95, 4.35, ce("R2Mg"))
        else:
            say(c, x0 + 2.85, 4.35, "one line at the mean")


def points(solvent, halogen):
    out = []
    with open(DATA, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["solvent"] == solvent and row["halogen"] == halogen:
                ends = [float(u) for u in row["mol_per_L"].split(" to ")]
                out.append((sum(ends) / len(ends), ends, float(row["mean_size"])))
    return out


@figure("i3-09-particles-counted", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The mean number of RMgX in one particle against the concentration. Chlorides in ether lie near 2 at all concentrations. Bromides in ether begin at 1 and "
            "climb to about 1.7 or 2. Chlorides and bromides in THF stay near 1.")
def counted(c):
    page(c, FULL, 2.9)
    x, y = (lambda m: 1.6 + 14.0 * m), (lambda s: 1.5 + 4.0 * (s - 0.9))
    for s in (1.0, 1.5, 2.0):
        c.segment((x(0), y(s)), (x(0.6), y(s)), color="light", width=0.8)
        say(c, x(0) - 0.15, y(s), f"{s:.1f}", pos="left", size="small")
    c.segment((x(0), y(0.9)), (x(0.6), y(0.9)), color="ink", width=1.0)
    c.segment((x(0), y(0.9)), (x(0), y(2.15)), color="ink", width=1.0)
    for k in range(7):
        c.segment((x(k / 10), y(0.9)), (x(k / 10), y(0.9) - 0.1), color="ink", width=1.0)
        say(c, x(k / 10), y(0.9) - 0.4, f"{k / 10:.1f}" if k else "0", size="small")
    say(c, 0.2, 7.0, "formulas in one particle", pos="right")
    say(c, 5.8, 0.4, "moles in a litre")
    for solvent, halogen, hue, full in (("diethyl ether", "Cl", CHLORINE, True), ("diethyl ether", "Br", OTHER, True), ("tetrahydrofuran", "Cl", CHLORINE, False),
                                        ("tetrahydrofuran", "Br", OTHER, False)):
        for m, ends, s in points(solvent, halogen):
            if len(ends) > 1:
                c.segment((x(ends[0]), y(s)), (x(ends[1]), y(s)), color=hue, width=1.2)
            if halogen == "Cl":
                c.rounded_rect(x(m) - 0.11, y(s) - 0.11, x(m) + 0.11, y(s) + 0.11, 0.01, fill=hue if full else "white", color=hue, width=1.3)
            else:
                c.circle((x(m), y(s)), 0.12, fill=hue if full else "white", color=hue, width=1.3)
    for k, (text, hue, full, square) in enumerate((("chloride in ether", CHLORINE, True, True), ("bromide in ether", OTHER, True, False),
                                                   ("chloride in THF", CHLORINE, False, True), ("bromide in THF", OTHER, False, False))):
        h = 5.5 - 0.6 * k
        if square:
            c.rounded_rect(10.34, h - 0.11, 10.56, h + 0.11, 0.01, fill=hue if full else "white", color=hue, width=1.3)
        else:
            c.circle((10.45, h), 0.12, fill=hue if full else "white", color=hue, width=1.3)
        say(c, 10.75, h, text, pos="right", size="small")


@figure("i3-09-same-product-all-the-same", size=(FULL, 2.45), aspect="auto", kind="mechanism",
        alt="On the left three particles, RMgX, R2Mg and a pair, below each other and joined by double arrows. From each an arrow goes to a carbonyl group in the "
            "middle. On the right the one product, in which R sits on the carbon atom.")
def same(c):
    page(c, FULL, 2.45)
    heights = (5.35, 3.35, 1.3)
    magnesium(c, 1.9, heights[0], "XR", 0)
    magnesium(c, 1.9, heights[1], "RR", 0)
    pair(c, 1.9, heights[2], 0)
    for a, b in ((4.85, 3.85), (2.85, 1.98)):
        c.arrow((1.8, a), (1.8, b), color=SHORE, width=1.2)
        c.arrow((2.0, b), (2.0, a), color=SHORE, width=1.2)
    for h, end in zip(heights, (3.95, 3.35, 2.75), strict=True):
        c.arrow((3.5, h), (5.5, end), color=GIFT, width=1.4)
    say(c, 4.75, 5.2, "R with its pair", color=GIFT, pos="right")

    def carbon(x, y, new):
        legs = ((-0.55, -0.85), (0.55, -0.85))
        for d in legs:
            c.segment((x, y), (x + d[0], y + d[1]), color="#7B8797", width=2.0)
        if new:
            c.segment((x, y), (x, y + 1.05), color="#7B8797", width=2.0)
            c.segment((x, y), (x - 1.1, y), color=GIFT, width=2.4)
            ball(c, x - 1.1, y, "R", 0.24)
            ball(c, x, y + 1.05, "O", 0.24)
            say(c, x + 0.4, y + 1.3, "$-$", size="small")
        else:
            for s in (-0.06, 0.06):
                c.segment((x + s, y), (x + s, y + 1.05), color="#7B8797", width=1.8)
            ball(c, x, y + 1.05, "O", 0.24)
        ball(c, x, y, "C", 0.24)

    carbon(6.6, 3.2, False)
    c.arrow((7.7, 3.35), (9.3, 3.35), color="ink", width=1.4)
    carbon(11.4, 3.2, True)
    say(c, 6.6, 1.55, "carbonyl group")
    say(c, 11.2, 1.55, "always the same")
    say(c, 11.2, 1.05, "new bond")


@figure("i3-09-check-which-solvent", size=(FULL, 1.35), aspect="auto", kind="drawing",
        alt="Three flasks. A has the constant 0.0025 and a mean size of 1.9. B has 0.25 and 1.0. C has 0.04 and 1.3.")
def which(c):
    page(c, FULL, 1.35)
    for k, (name, constant, size) in enumerate((("A", "0.0025", "1.9"), ("B", "0.25", "1.0"), ("C", "0.04", "1.3"))):
        x = 0.3 + 4.45 * k
        c.rounded_rect(x, 0.35, x + 4.0, 3.1, 0.2, color=EDGE, width=1.1, fill=SOFT)
        say(c, x + 2.0, 2.6, bold(name))
        say(c, x + 2.0, 1.75, rf"$K = {constant}$")
        say(c, x + 2.0, 0.95, f"mean size {size}")
