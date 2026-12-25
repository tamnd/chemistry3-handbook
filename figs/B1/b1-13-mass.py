"""B1, Chapter 13, Section 4: the spray, the family of peaks, a protein cut into pieces and its list of masses."""

import math
import re

import numpy as np
from _b1 import DNA, PLUS, PROTEIN, WRONG, badge, blob, page, tint
from _b1_13 import GREY, PROTON, axis, body, lines, peak, strokes, words
from chb.figlib import FULL, figure
from chb.figlib.tikz import BACK

COLOURS = "real"
W = FULL * 2.54
WATER = "#DCEBF7"
LYSOZYME = 14305.117                    # g/mol, four bridges closed
UBIQUITIN = "MQIFVKTLTGKTITLEVEPSDTIENVKAKIQDKEGIPPDQQRLIFAGKQLEDGRTLSDYNIQKESTLHLVLRLRGG"
HEN = ("KVFGRCELAAAMKRHGLDNYRGYSLGNWVCAAKFESNFNTQATNRNTDGSTDYGILQINSRWWCNDGRTPGSRNLCNIPCSALLSSDITASVNCAKKIVSDGNGMNAWVAWRNRCKGTDVQAWIRGCRL")
# masses of the residues with the lightest isotopes, g/mol
MONO = {"G": 57.02146, "A": 71.03711, "S": 87.03203, "P": 97.05276, "V": 99.06841, "T": 101.04768, "C": 103.00919, "L": 113.08406, "I": 113.08406,
        "N": 114.04293, "D": 115.02694, "Q": 128.05858, "K": 128.09496, "E": 129.04259, "M": 131.04049, "H": 137.05891, "F": 147.06841, "R": 156.10111,
        "Y": 163.06333, "W": 186.07931}


def pieces(s):
    """The pieces that trypsin makes: a cut behind K and R, but not before P."""
    return re.findall(r".*?[KR](?!P)|.+$", s)


def one(s):
    """m/z of a piece with one proton."""
    return sum(MONO[a] for a in s) + 18.01056 + 1.00728


assert len(UBIQUITIN) == 76 and len(HEN) == 129
assert [round(one(p), 3) for p in pieces(UBIQUITIN)] == [765.433, 519.314, 1787.927, 218.150, 503.282, 1039.517, 648.408, 717.353, 1081.552, 1067.621, 288.203, 133.061]


@figure("b1-13-spray-of-drops", size=(FULL, 2.3), kind="particles",
        alt="From left to right. A fine needle with liquid, marked high voltage. A drop with eight plus charges and one protein in it. A smaller drop with the same eight "
            "charges, close together. Four small drops, one of them with the protein. Last, the protein by itself with four protons.")
def spray(c):
    page(c, FULL, 2.3)
    y = 2.9
    c.polygon([(0.2, y - 0.5), (1.5, y - 0.5), (2.4, y - 0.12), (2.4, y + 0.12), (1.5, y + 0.5), (0.2, y + 0.5)], fill=WATER, color="ink", width=1.1)
    c.polygon([(2.4, y - 0.12), (2.95, y), (2.4, y + 0.12)], fill=WATER, color="#7DB7E8", width=0.9)
    words(c, (1.2, y - 0.95), "the needle,", pos="center", gap=0)
    words(c, (1.2, y - 1.35), "high voltage", pos="center", gap=0)

    def drop(x, y, r, n, seed=2, a0=0.0, b=0.15):
        c.circle((x, y), r, fill=WATER, color="#7DB7E8", width=1.1)
        for k in range(n):
            a = 2 * math.pi * k / n + a0
            badge(c, "plus", x + (r - b * 0.9) * math.cos(a), y + (r - b * 0.9) * math.sin(a), b)
    drop(4.45, y, 1.0, 8)
    body(c, "", 4.45, y, 0.36, PROTEIN)
    drop(6.9, y, 0.66, 8)
    body(c, "", 6.9, y, 0.30, PROTEIN)
    for dx, dy, n, inside in ((-0.55, 0.62, 2, False), (0.45, 0.85, 2, False), (0.55, -0.55, 3, True), (-0.45, -0.7, 1, False)):
        r = 0.46 if inside else 0.27
        drop(9.3 + dx, y + dy, r, n, a0=0.7, b=0.13)
        if inside:
            body(c, "", 9.3 + dx, y + dy, 0.24, PROTEIN)
    pts = blob(c, 12.15, y, 0.62, seed=2, colour=PROTEIN, k=0.72, rough=0.08)
    for k in (8, 27, 45, 62):
        badge(c, "plus", *pts[k], 0.17)
    for x0, x1 in ((3.0, 3.4), (5.55, 6.1), (7.7, 8.2), (10.6, 11.25)):
        c.arrow((x0, y), (x1, y), color="mutedtext", width=1.0)
    for x, t in ((4.45, ["a drop"]), (6.9, ["water leaves,", "the charge stays"]), (9.3, ["it bursts"]), (12.15, ["one protein", "with its protons"])):
        for k, u in enumerate(t):
            words(c, (x, 5.35 - 0.42 * k), u, "ink", "center", 0)
    for x, r in ((4.45, 1.0), (6.9, 0.66)):
        for a in (60, 120):
            u = math.radians(-a)
            c.arrow((x + (r + 0.12) * math.cos(u), y + (r + 0.12) * math.sin(u)), (x + (r + 0.5) * math.cos(u), y + (r + 0.5) * math.sin(u)), color="#7DB7E8", width=0.9)
    words(c, (5.7, 1.0), "water", "#3B82A6", "center", 0)


def hills(c, x0, w, y, lo, hi, tops, colour, sigma=2.2):
    """A computed spectrum: one narrow hill for each (place, height in cm)."""
    xs = sorted({*np.linspace(lo, hi, 60), *[m + d for m, _ in tops for d in np.linspace(-3.2 * sigma, 3.2 * sigma, 25)]})
    pts = [(x0 + w * (v - lo) / (hi - lo), y + sum(h * math.exp(-(((v - m) / sigma) ** 2) / 2) for m, h in tops)) for v in xs if lo <= v <= hi]
    c.path(pts, color=colour, width=1.2)


@figure("b1-13-family-of-peaks", size=(FULL, 2.6), kind="spectrum",
        alt="A spectrum with m/z from 1000 to 1900. Six narrow peaks: 13 protons at 1101.40, 12 at 1193.10, 11 at 1301.47, 10 at 1431.52, 9 at 1590.46 and 8 at 1789.15. "
            "The peaks with 10 and 11 protons are the highest. The distances grow from left to right.")
def family(c):
    page(c, FULL, 2.6)
    x0, w, y, lo, hi = 0.4, 12.7, 1.2, 1040, 1860
    axis(c, x0, w, y, lo, hi, range(1100, 1801, 100), "$m/z$")
    zs = range(13, 7, -1)
    high = {z: 4.1 * math.exp(-(((z - 10.4) / 1.15) ** 2) / 2) for z in zs}
    hills(c, x0, w, y, lo, hi, [(peak(LYSOZYME, z), high[z]) for z in zs], PROTEIN)
    for z in zs:
        m = peak(LYSOZYME, z)
        p = (x0 + w * (m - lo) / (hi - lo), y + high[z])
        words(c, (p[0], p[1] + 0.42), f"{z}+", PROTEIN, "above", 1)
        words(c, p, f"{m:.2f}", "ink", "above", 1)
    assert [f"{peak(LYSOZYME, z):.2f}" for z in zs] == ["1101.40", "1193.10", "1301.47", "1431.52", "1590.46", "1789.15"]


@figure("b1-13-cut-into-pieces", size=(FULL, 3.1), kind="drawing",
        alt="The 76 letters of ubiquitin in two rows with a red mark behind each K and R. Below, a list in three columns: MQIFVK 765.43, TLTGK 519.31, TITLEVEPSDTIENVK "
            "1787.93, AK 218.15, IQDK 503.28, EGIPPDQQR 1039.52, LIFAGK 648.41, QLEDGR 717.35, TLSDYNIQK 1081.55, ESTLHLVLR 1067.62, LR 288.20, GG 133.06.")
def cuts(c):
    page(c, FULL, 3.1)
    d, x0 = 0.318, 0.35
    parts = pieces(UBIQUITIN)
    i = 0
    for k, p in enumerate(parts):
        for j, a in enumerate(p):
            row, col = divmod(i, 38)
            x, y = x0 + (col + 0.5) * d + 0.3, 6.6 - 1.25 * row
            c.polygon([(x - d / 2, y - 0.28), (x + d / 2, y - 0.28), (x + d / 2, y + 0.28), (x - d / 2, y + 0.28)], fill=tint(PROTEIN, 0.72 if k % 2 else 0.88), color=None,
                      layer=BACK)
            words(c, (x, y), a, WRONG if j == len(p) - 1 and k < 11 else "ink", "center", 0)
            if j == len(p) - 1 and k < 11:
                c.segment((x + d / 2, y - 0.42), (x + d / 2, y + 0.42), color=WRONG, width=1.5)
            i += 1
    c.segment((12.75, 6.6), (13.0, 6.6), color="muted", width=1.0)
    words(c, (0.62, 7.3), "amino end", gap=0)
    words(c, (12.78, 4.62), "acid end", pos="left", gap=0)
    c.segment((0.35, 5.35), (0.6, 5.35), color="muted", width=1.0)
    for k, p in enumerate(parts):
        col, row = divmod(k, 4)
        x, y = (0.65, 5.9, 10.0)[col], 3.45 - 0.72 * row
        c.text((x, y), r"\strut " + p, pos="right", gap=0, color="ink")
        words(c, (x + (4.55, 3.4, 3.1)[col], y), f"{one(p):.2f}", PROTEIN, "left", 0)
    words(c, (0.65, 4.12), "pieces, and $m/z$ with one proton", gap=0)


@figure("b1-13-list-against-list", size=(FULL, 2.9), kind="spectrum",
        alt="Three rows of strokes over one axis m/z from 100 to 2400. The middle row has the twelve measured pieces. Above it, the computed strokes of ubiquitin stand at the "
            "same places, joined by thin lines. Below, the computed strokes of lysozyme stand at other places.")
def two_lists(c):
    page(c, FULL, 2.9)
    x0, w, lo, hi = 2.4, 10.8, 100, 2400
    rng = np.random.default_rng(1977)
    ub = [one(p) for p in pieces(UBIQUITIN)]
    ly = sorted({round(one(p), 2) for p in pieces(HEN)})
    seen = [m + rng.normal(0, 0.006) for m in ub]
    assert min(abs(a - b) for a in seen for b in ly) > 0.9
    for y, t, vals, colour in ((5.35, ["ubiquitin,", "computed"], ub, PROTEIN), (3.5, ["measured", "(simulated)"], seen, "ink"), (1.65, ["lysozyme,", "computed"], ly, GREY)):
        at = strokes(c, x0, w, y, 1.0, lo, hi, vals, colour, 1.4)
        c.segment((x0, y), (x0 + w, y), color="muted", width=0.8)
        lines(c, (0.1, y + 0.5), t, colour if colour != "ink" else "ink", gap=0)
    for a in ub:
        c.segment((at(a), 4.5), (at(a), 5.35), color=PROTEIN, width=0.6, dash="dashed")
    axis(c, x0, w, 1.35, lo, hi, (500, 1000, 1500, 2000), "$m/z$")


P = ("MAEGLTK", "SVDDFR", "WLNQEAK", "TGYVIPR", "HLESAGK", "DDLFEYR", "LYQSVPK")
Q = ("GSHLTEDWR", "AVNEYLK", "TPLSGFDK", "TEIAGWR", "LYQSVPK", "DTHNLIR")
MEASURED = (834.48, 836.44, 864.46, 912.40, 1100.50)


@figure("b1-13-check-which-protein", size=(0.95 * FULL, 3.0), kind="spectrum",
        alt="Three rows of strokes. Protein P: 738.34, 741.39, 749.39, 805.46, 834.47, 888.46 and 957.43. Measured (simulated): 834.48, 836.44, 864.46, 912.40 and 1100.50. "
            "Protein Q: 832.43, 834.47, 836.45, 864.45, 868.46 and 1100.51.")
def which(c):
    page(c, 0.95 * FULL, 3.0)
    x0, w, lo, hi = 1.95, 10.6, 725, 1115
    rows = ((5.3, "P", sorted(round(one(s), 2) for s in P), PROTEIN), (3.2, ["measured", "(simulated)"], MEASURED, "ink"), (1.1, "Q", sorted(round(one(s), 2) for s in Q), DNA))
    for y, t, vals, colour in rows:
        at = strokes(c, x0, w, y, 0.75, lo, hi, vals, colour, 1.5)
        c.segment((x0, y), (x0 + w, y), color="muted", width=0.8)
        lines(c, (0.1, y + 0.37), t if isinstance(t, list) else [f"protein {t}"], colour, gap=0)
        place = []
        for v in vals:
            u = at(v)
            u = max(u, place[-1] + 1.02) if place else u
            place.append(u)
        shift = [0.0] * len(place)
        for i in range(len(place) - 1, -1, -1):              # spread a crowd to both sides
            shift[i] = at(vals[i]) - place[i]
        groups, start = [], 0
        for i in range(1, len(place) + 1):
            if i == len(place) or place[i] - place[i - 1] > 1.03:
                groups.append((start, i))
                start = i
        for a, b in groups:
            m = sum(shift[a:b]) / (b - a)
            for i in range(a, b):
                place[i] += m
        for v, u in zip(vals, place):
            c.path([(at(v), y + 0.75), (at(v), y + 0.85), (u, y + 1.05)], color=colour, width=0.5)
            words(c, (u, y + 1.0), f"{v:.2f}", "ink", "above", 0)
    axis(c, x0, w, 0.95, lo, hi, (), "")
    lost = [m for m in MEASURED if min(abs(m - one(s)) for s in Q) > 0.02]
    assert lost == [912.40] and abs(912.40 - one("TEIAGWR") - 79.966) < 0.02 and sum(min(abs(m - one(s)) for s in P) < 0.02 for m in MEASURED) == 1


@figure("b1-13-problem-mixed-family", size=(FULL, 2.5), kind="spectrum",
        alt="A spectrum with eight narrow peaks of similar height at m/z 1305.4, 1357.5, 1364.6, 1419.2, 1429.6, 1486.7, 1501.0 and 1561.0.")
def mixed(c):
    page(c, FULL, 2.5)
    x0, w, y, lo, hi = 0.4, 12.7, 1.2, 1285, 1585
    axis(c, x0, w, y, lo, hi, range(1300, 1581, 50), "$m/z$")
    tops = [(peak(m, z), 3.1 * f * math.exp(-(((z - 21.4) / 2.6) ** 2) / 2)) for m, f in ((30000, 0.8), (31200, 1.0)) for z in (20, 21, 22, 23)]
    assert [round(m, 1) for m, _ in sorted(tops)] == [1305.4, 1357.5, 1364.6, 1419.2, 1429.6, 1486.7, 1501.0, 1561.0]
    hills(c, x0, w, y, lo, hi, tops, DNA, 0.8)
    side = {1486.7: -0.35, 1501.0: 0.3, 1357.5: -0.32, 1364.6: 0.42, 1419.2: -0.3, 1429.6: 0.42}
    for m, h in tops:
        x = x0 + w * (m - lo) / (hi - lo)
        u = x + side.get(round(m, 1), 0.0)
        c.segment((x, y + h + 0.05), (u, 4.75), color="muted", width=0.5)
        words(c, (u, 4.75), f"{m:.1f}", "ink", "above", 1)


_ = (PLUS, PROTON)
