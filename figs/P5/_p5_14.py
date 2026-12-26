"""Shared by the figures of P5, Chapter 14: the traced records and the tables of lines of the data set nbs-gas-bands-1960, the calculated
bands of the gases of the closed list, a library of seen spectra with a match number, and the strips.

The list of the gases of this chapter is closed (docs/plan/volumes/P5.md, Section 7): CO, CO2, NH3, CH4, H2O, HCl, HBr, N2O and C2H2,
and N2 and O2 in Raman light. No figure adds another gas.
Run the file by itself: it prints the numbers of the text.
"""

import csv
import functools
import math
import random
from pathlib import Path

from _p5 import GREY, LOST, RIGHT, SHAKE, STRUT, TURN, WRONG, cross, hook, molecule, page, says, tint
from _p5_01 import pen
from _p5_05 import base, say, side
from _p5_ideas import box, link
from _p5_numbers import HCL_P, HCL_R, MASS, PAIRS, band, crowd, gauss, heat, length

from chb.figlib import BACK, FULL, MARK, figure
from chb.figlib.physics import Frame

W = 2.54 * FULL                                                      # the width of the page in centimetres
BLUE, BROWN, RED, VIOLET = "#1D4ED8", "#9A3412", "#BE123C", "#7C3AED"
DATA = Path(__file__).resolve().parents[2] / "data" / "P5"
NBS = DATA / "nbs-gas-bands-1960" / "extract"
OXYGEN, NITROGEN, CARBON, HYDROGEN = MASS["O"], MASS["N"], MASS["C"], MASS["H"]


def rows(name):
    with open(NBS / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


# ------------------------------------------------------------------------------------------------- measured
def lines(gas):
    """The places of the table of this gas, in cm⁻¹, by the name in the first column."""
    out = {}
    for r in rows(gas + "-lines.csv"):
        first = r.get("line") or r["number"]
        out[first] = float(r.get("observed_cm-1") or r["calculated_cm-1"])
    return out


def record(name, strip=None):
    """The traced curve: a list of (wavenumber, top, bottom), 0 at the highest ink and 100 at the lowest."""
    return [(float(r["wavenumber_cm-1"]), float(r["top"]), float(r["bottom"])) for r in rows(name + "-record.csv")
            if strip is None or r["strip"] == str(strip)]


def strip(c, gas, y, h, low, high, ticks, letter="", x0=0.9, x1=12.9, strips=None, numbers=True, colour="ink", width=0.3, trace=None):
    """One traced strip of the pen from low to high (cm⁻¹), h centimetres high with its floor at y, and its axis below.
    Gives the function from a place to its x."""
    def x(v):
        return x0 + (x1 - x0) * (v - low) / (high - low)
    for s in strips or sorted({r["strip"] for r in rows(gas + "-record.csv")}) if trace is None else (0,):
        part = [t for t in (record(gas, s) if trace is None else trace) if low <= t[0] <= high]
        if part:
            pen(c, sorted(part), x, y, y + h, width=width) if colour == "ink" else pen(c, sorted(part), x, y, y + h, width=width, colour=colour)
    c.arrow((x0 - 0.1, y - 0.1), (x1 + 0.3, y - 0.1), width=0.8)
    for t in ticks:
        c.tick((x(t), y - 0.1), (0, 1))
        if numbers:
            say(c, x(t), y - 0.35, f"{t:g}".replace("-", "−"), pos="center", size="footnotesize")
    if letter:
        say(c, 0.1, y + h / 2, letter, size="normalsize")
    return x


def mark(c, x, y, colour=RED, r=0.1):
    """A small triangle under a tooth, with its tip at (x, y)."""
    c.polygon([(x, y), (x - r, y - 2.1 * r), (x + r, y - 2.1 * r)], color=colour, width=0.5, fill=colour, layer=MARK)


def table(c, x, y, heads, body, step=0.52, first=None, size="small", rule=13.3):
    """Rows of short words: x is a list of the left ends of the columns, y the height of the head."""
    for u, w in zip(x, heads):
        say(c, u, y, w, color="mutedtext", size=size)
    c.segment((x[0], y - 0.6 * step), (rule, y - 0.6 * step), width=0.8)
    for k, row in enumerate(body):
        v = y - (k + 1.15) * step
        for i, (u, w) in enumerate(zip(x, row)):
            say(c, u, v, w, size=size, color=first[k] if first and i == 0 else "ink")
        c.segment((x[0], v - 0.5 * step), (rule, v - 0.5 * step), color="light", width=0.4)
    return y - (len(body) + 0.65) * step


def hcl_record():
    with open(DATA / "hcl-band-1960" / "extract" / "record.csv", encoding="utf-8") as f:
        return [(float(r["wavenumber_cm-1"]), float(r["top"]), float(r["bottom"])) for r in csv.DictReader(f)]


def rasetti(gas):
    """The shifts of the pairs of teeth that Rasetti's plate shows, in cm⁻¹."""
    folder = DATA / "rasetti-1929" / "extract"
    with open(folder / "scale.csv", encoding="utf-8") as f:
        k = {r["gas"]: float(r["cm-1_per_pixel"]) for r in csv.DictReader(f)}[gas]
    with open(folder / "teeth.csv", encoding="utf-8") as f:
        return [k * (float(r["right_px"]) - float(r["left_px"])) / 2 for r in csv.DictReader(f) if r["gas"] == gas and r["left_px"] and r["right_px"]]


# ------------------------------------------------------------------------------------------------- calculated
def straight(origin, b0, b1, needle=0.0, every=1, weak=1.0, T=298, top=None):
    """The lines (place, strength) of a band of a straight molecule. every = 2: only the even lower levels exist. weak: the share of the
    even levels against the odd ones (1/3 for C2H2). needle: the strength of the Q branch against the largest line."""
    out = []
    for _, j, p, s in band(origin, b0, b1, T, 0.0, top):
        if every == 2 and j % 2:
            continue
        out.append((p, s * (weak if j % 2 == 0 else 1)))
    if needle:
        n = crowd(b0, T, 0.0, top)
        most = max(n)
        for j, x in enumerate(n):
            if j and not (every == 2 and j % 2):
                out.append((origin + (b1 - b0) * j * (j + 1), needle * x / most * (weak if j % 2 == 0 else 1)))
    return sorted(out)


def seen(sticks, x, width):
    return sum(s * gauss(x, p, width) for p, s in sticks if abs(x - p) < 4 * width)


CO = PAIRS["CO"]
CO_B0, CO_B1 = CO.be - CO.alpha / 2, CO.be - 1.5 * CO.alpha


# The bands of the gases of the list that take infrared light, for the library: (place, how strong against the strongest one of the gas,
# how wide the band is when nobody sees its teeth). The places are those of the text; the strengths and widths of the library are our
# choice where no table is named, and the page says so.
BANDS = {"CO": [(2143, 1.0, 110)],
         "CO2": [(667, 0.10, 50), (2349, 1.0, 55)],                                    # 54 and 548 km/mol
         "N2O": [(589, 0.02, 60), (1285, 0.16, 70), (2224, 1.0, 70)],                  # 7.0, 54.7 and 345 km/mol
         "CH4": [(1306, 0.48, 130), (3019, 1.0, 170)],
         "H2O": [(1595, 1.0, 330), (3756, 0.7, 330)],
         "NH3": [(950, 1.0, 200), (1627, 0.2, 200)],
         "HCl": [(2886, 1.0, 230)], "HBr": [(2559, 1.0, 210)],
         "C2H2": [(730, 1.0, 60), (3289, 0.4, 70)]}
GRID = [450 + 10 * k for k in range(360)]


@functools.cache
def coarse(gas):
    """The spectrum of a gas as a coarse machine sees it: two hills for each band, on the grid of the library."""
    out = []
    for x in GRID:
        y = 0.0
        for p, s, w in BANDS[gas]:
            y += s * (gauss(x, p - w / 4, w / 1.7) + gauss(x, p + w / 4, w / 1.7))
        out.append(y)
    m = max(out)
    return tuple(v / m for v in out)


def match(a, b):
    """The match number: 1 for two curves of the same form, 0 for two that share nothing (the cosine)."""
    return sum(x * y for x, y in zip(a, b)) / math.sqrt(sum(x * x for x in a) * sum(y * y for y in b))


def noisy(curve, noise, seed, water=0.0, floor=0.0):
    """The same curve with noise, with some water of the room, and with a floor that rises to one side."""
    dice, wet = random.Random(seed), coarse("H2O")
    return [y + dice.gauss(0, noise) + water * w + floor * k / len(curve) for k, (y, w) in enumerate(zip(curve, wet))]


def ranking(curve, library):
    return sorted(((match(curve, coarse(g)), g) for g in library), reverse=True)


def check():
    co = lines("co")
    r = {int(k[1:]): v for k, v in co.items() if k[0] == "R"}
    q = {int(k[1:]): v for k, v in co.items() if k[0] == "P"}
    print("CO  P1", q[1], "R2", r[2], "R2-P1", round(r[2] - q[1], 2), "steps R", [(j, round(r[j + 1] - r[j], 2)) for j in sorted(r) if j + 1 in r],
          "steps P", [(j, round(q[j] - q[j + 1], 2)) for j in sorted(q) if j + 1 in q])
    # differences with one ceiling: R(J-1) - P(J+1) = 4 B0 (J + 1/2); with one floor: R(J) - P(J) = 4 B1 (J + 1/2)
    x = [(r[j - 1] - q[j + 1]) / (4 * (j + 0.5)) for j in range(1, 27) if j - 1 in r and j + 1 in q]
    y = [(r[j] - q[j]) / (4 * (j + 0.5)) for j in range(1, 27) if j in r and j in q]
    b0, b1 = sum(x[:6]) / 6, sum(y[:6]) / 6
    be = b0 + (b0 - b1) / 2
    print("    B0", round(b0, 4), "B1", round(b1, 4), "Be", round(be, 4), "Re", round(length(CO.mr, be), 2), "from 1.9:", round(length(CO.mr, 1.9), 1))
    c2 = lines("co2")
    print("CO2 hole", round(c2["R0"] - c2["P2"], 2), "R", [round(c2[f"R{j+2}"] - c2[f"R{j}"], 2) for j in (0, 4, 8, 12, 18, 26)],
          "P", [round(c2[f"P{j}"] - c2[f"P{j+2}"], 2) for j in (2, 6, 10, 20, 30, 42)])
    b = [(c2[f"R{j-2}"] - c2[f"P{j}"]) / (4 * (j - 0.5)) for j in range(2, 29, 2)]       # common upper J' = j-1
    print("    B0 from pairs with one ceiling", [round(x, 4) for x in b][:5], "R", round(math.sqrt(16.857629 * 1 / (2 * OXYGEN * sum(b) / len(b))) * 100, 2))
    n2o = lines("n2o")
    print("N2O", n2o)
    print("    B0 from R11-P13", round((n2o["R11"] - n2o["P13"]) / 50, 4), "R13-P15", round((n2o["R13"] - n2o["P15"]) / 58, 4))
    hbr = lines("hbr")
    v = [hbr[str(k)] for k in range(1, 25)]
    print("HBr steps", [round(b - a, 1) for a, b in zip(v, v[1:])])
    h = rows("hbr-lines.csv")
    H79 = {int(r["number"]): float(r["h79br_cm-1"]) for r in h}
    b0 = [(H79[10 + j - 1] - H79[9 - j]) / (4 * (j + 0.5)) for j in range(1, 8)]
    b1 = [(H79[10 + j] - H79[10 - j]) / (4 * (j + 0.5)) for j in range(1, 8)]
    mr = MASS["H"] * 78.9183376 / (MASS["H"] + 78.9183376)
    B0, B1 = sum(b0) / 7, sum(b1) / 7
    print("    B0", [round(x, 3) for x in b0], round(B1, 3), "Be", round(B0 + (B0 - B1) / 2, 3), "Re", round(length(mr, B0 + (B0 - B1) / 2), 1))
    print("    twins", sorted({round(float(r["h79br_cm-1"]) - float(r["h81br_cm-1"]), 2) for r in h}))
    for m in (78.9183376, 80.9162906):
        print("    mr", MASS["H"] * m / (MASS["H"] + m))
    q = lines("c2h2")
    q = {int(k): p for k, p in q.items()}
    print("C2H2 18 -> 6..18", round((q[18] - q[8]) / 10, 3), "19..42", round((q[42] - q[19]) / 23, 3))
    print("NH3", [round(b - a, 1) for a, b in zip(list(lines("nh3").values()), list(lines("nh3").values())[1:])])
    print("HCl hole", HCL_R[0][0] - HCL_P[0][0], "twins", [round(a - b, 2) for a, b in HCL_R], [round(a - b, 2) for a, b in HCL_P])
    for g in ("N2", "O2"):
        p = rasetti(g)
        print(g, [round(x, 1) for x in p], "mean step", round((p[-1] - p[0]) / (len(p) - 1), 2), "4B", round(4 * PAIRS[g].be, 2), "first line", round(6 * (PAIRS[g].be - PAIRS[g].alpha / 2), 2))
    lib = [g for g in BANDS if g != "N2O"]
    print("N2O without itself:", [(round(s, 3), g) for s, g in ranking(noisy(coarse("N2O"), 0.02, 5), lib)][:4])
    for g in BANDS:
        print(g, [(round(s, 3), x) for s, x in ranking(noisy(coarse(g), 0.03, 7, 0.1), list(BANDS))][:3])


if __name__ == "__main__":
    check()
