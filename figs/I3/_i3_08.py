"""The numbers and the drawings of I3, Chapter 8 (insertion and elimination).

    octa(c, (3, 3), up="CH3", fl="CO", fr="CO", bl="CO", br="CO", down="CO")      # a complex with six places, seen from the side
    look(c, (3, 3), "acetyl", ("mark", "CO", "CO", "CO"))                         # the same, seen from above: the middle and four places round it

A marked carbon monoxide is always a filled field with the word 13CO, an empty place is a dashed ring with the word "empty", and the methyl group
and the acetyl group have a field of their own. So each figure reads in grey too. Run the file to check the numbers.
"""

import csv
import math
import os
from fractions import Fraction

from _i3 import CARBON, EMPTY, HYDROGEN, METAL, OTHER, OXYGEN, SHORE, curl, say

from chb.figlib import tint

CAL, GAS, KB, PLANCK = 4.184, 8.314462618, 1.380649e-23, 6.62607015e-34
MARK = OTHER

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data", "I3")


def rows_of(folder, name):
    with open(os.path.join(DATA, folder, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


# --- words in fields

WORD = {"CO": r"$\mathrm{CO}$", "mark": r"$\mathrm{^{13}CO}$", "CH3": r"$\mathrm{CH_3}$", "acetyl": r"$\mathrm{COCH_3}$", "heavy": r"$\mathrm{^{13}COCH_3}$",
        "Mn": r"$\mathrm{Mn}$", "empty": "empty", "L": r"$\mathrm{L}$", "S": "solvent", "H": r"$\mathrm{H}$", "?": "?"}
HALF = {"CO": 0.33, "mark": 0.42, "CH3": 0.4, "acetyl": 0.62, "heavy": 0.72, "Mn": 0.34, "empty": 0.46, "L": 0.28, "S": 0.76, "H": 0.26, "?": 0.28}


def chip(c, p, what, high=0.25, wide=None):
    """One neighbour as a field with its word, at p."""
    x, y = p
    w = wide or HALF[what]
    if what == "empty":
        c.rounded_rect(x - w, y - high, x + w, y + high, 0.2, color=EMPTY, width=1.2, fill="white", dash="dashed")
        say(c, x, y, "empty", color=EMPTY, size="footnotesize")
        return
    hue, light = {"mark": (MARK, 0.72), "heavy": (MARK, 0.72), "CH3": (HYDROGEN, 0.78), "H": (HYDROGEN, 0.78), "acetyl": (HYDROGEN, 0.78),
                  "S": (EMPTY, 0.85), "L": ("#7C3AED", 0.85), "?": (SHORE, 0.8)}.get(what, (SHORE, 1.0))
    c.rounded_rect(x - w, y - high, x + w, y + high, 0.1, color=hue, width=1.5 if what in ("mark", "heavy") else 0.9, fill=tint(hue, light) if light < 1 else "white")
    say(c, x, y, WORD[what], size="small" if what != "S" else "footnotesize")


def metal(c, o, word="M", r=0.36):
    c.circle(o, r, fill="#CBD5E1", color=METAL, width=1.2)
    say(c, *o, rf"$\mathrm{{{word}}}$", size="small")


# --- a complex with six places, from the side

PLACE = {"up": (0.0, 1.12), "down": (0.0, -1.12), "bl": (-1.08, 0.42), "br": (1.08, 0.42), "fl": (-1.08, -0.42), "fr": (1.08, -0.42)}


def octa(c, o, s=1.0, word="Mn", **held):
    """Six places round a metal, seen from the side: bl and br lie behind, fl and fr in front. held names what stands there; a place that is
    left out is not drawn. Gives the places on the page."""
    more = {k: max(0.0, HALF[held.get(k) or "CO"] - 0.42) * (-1 if k in ("bl", "fl") else 1 if k in ("br", "fr") else 0) for k in PLACE}
    at = {k: (o[0] + s * x + more[k], o[1] + s * y) for k, (x, y) in PLACE.items()}                    # a wide word stands farther out
    for k in ("bl", "br", "up", "down", "fl", "fr"):
        if held.get(k) in (None, "empty"):
            continue
        p = at[k]
        if k in ("fl", "fr"):                                          # a wedge comes to the reader
            d = math.dist(o, p)
            u = ((p[0] - o[0]) / d, (p[1] - o[1]) / d)
            a, b = (-u[1] * 0.075, u[0] * 0.075), (u[1] * 0.075, -u[0] * 0.075)
            c.polygon([o, (p[0] + a[0], p[1] + a[1]), (p[0] + b[0], p[1] + b[1])], color=None, fill=CARBON)
        else:
            c.segment(o, p, color=CARBON, width=1.7, dash="dashed" if k in ("bl", "br") else "solid")
    metal(c, o, word)
    for k, what in held.items():
        if what:
            chip(c, at[k], what)
    return at


# --- the same from above: the middle, and four places round it

ROUND = ((0.0, 1.0), (1.0, 0.0), (0.0, -1.0), (-1.0, 0.0))


def look(c, o, middle, four, r=0.95, shade=None):
    """The complex seen from above, along the line through the middle group and the metal. four begins at the top and goes with the clock. The CO
    under the metal is hidden. Gives the four places."""
    at = [(o[0] + 1.12 * r * x, o[1] + r * y) for x, y in ROUND]
    c.polygon(at, color=SHORE, width=0.8, fill=shade or "#F8FAFC")
    for p, what in zip(at, four, strict=True):
        if what != "empty":
            c.segment(o, p, color=CARBON, width=1.5)
    for p, what in zip(at, four, strict=True):
        chip(c, p, what)
    chip(c, o, middle)
    return at


def go(c, p, q, bulge=0.35, hue=OXYGEN):
    curl(c, p, q, bulge, hue=hue, width=1.6)


# --- chains of carbon as lines


def corners(n, double=None, z=False, bond=0.62, start=30.0):
    """The places of n carbon atoms of a chain. double = 2 is the double line from atom 2 to atom 3; with z its two arms lie on one side."""
    pts, way, sign = [(0.0, 0.0)], start, -1
    for k in range(1, n):
        a = math.radians(way)
        pts.append((pts[-1][0] + bond * math.cos(a), pts[-1][1] + bond * math.sin(a)))
        if not (z and k == double):                                    # after a Z bond the chain bends to the same side once more
            way += 60 * sign
            sign = -sign
        else:
            way += -60 * sign
    return pts


def chain(c, o, n, double=None, z=False, bond=0.62, start=30.0, hue="ink", width=1.6, turn=0.0):
    """A chain with its middle at o. Gives the places of its atoms."""
    pts = corners(n, double, z, bond, start)
    a = math.radians(turn)
    pts = [(math.cos(a) * x - math.sin(a) * y, math.sin(a) * x + math.cos(a) * y) for x, y in pts]
    mx, my = ((min(p[i] for p in pts) + max(p[i] for p in pts)) / 2 for i in (0, 1))
    pts = [(o[0] + x - mx, o[1] + y - my) for x, y in pts]
    c.path(pts, color=hue, width=width)
    if double:
        beside(c, pts[double - 1], pts[double], hue, width, pts[double + 1] if double + 1 < n else pts[double - 2])
    return pts


def beside(c, p, q, hue="ink", width=1.6, near=None, gap=0.095, short=0.14):
    """The second line of a double bond, on the side of the place near."""
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    v = (-u[1], u[0])
    if near and (near[0] - p[0]) * v[0] + (near[1] - p[1]) * v[1] < 0:
        v = (-v[0], -v[1])
    c.segment((p[0] + gap * v[0] + short * d * u[0], p[1] + gap * v[1] + short * d * u[1]),
              (q[0] + gap * v[0] - short * d * u[0], q[1] + gap * v[1] - short * d * u[1]), color=hue, width=width)


# --- the shares of a mark


def walk_back(marks, lost, story="walk"):
    """The acetyl complex loses the CO at the place lost (0 to 3) of the four beside the acetyl group. Gives where the marks stand to the methyl
    group afterwards: a sorted tuple of cis and trans."""
    left = [m for m in marks if m != lost]
    if story == "walk":                                               # the methyl group goes into the hole, the old carbon stays in the middle
        return tuple(sorted("trans" if (m - lost) % 4 == 2 else "cis" for m in left))
    return tuple("cis" for _ in left)                                  # the CO goes into the hole, the methyl group stays in the middle


def shares(marks, story="walk"):
    out = {}
    for lost in range(4):
        k = walk_back(marks, lost, story)
        out[k] = out.get(k, 0) + Fraction(1, 4)
    return out


def throws():
    """The rows of data/I3/label-shares: (story, throws) to the numbers of none, cis and trans."""
    return {(r["story"], int(r["throws"])): (int(r["none"]), int(r["cis"]), int(r["trans"])) for r in rows_of("label-shares", "throws.csv")}


# --- bands in cm-1 with light and with heavy carbon, johnsoncarbonylation2020 from the paper of 1967

AXIAL = {"acyl": (1664, 1625), "trans acetyl": (2003, 1963), "trans methyl": (1991, 1949)}


def heavier(band, light=12.0, heavy=13.00335484, other=15.99491462):
    """The band of a lone C=O when its carbon atom is replaced by a heavier one."""
    mu = lambda a: a * other / (a + other)
    return band * math.sqrt(mu(light) / mu(heavy))


# --- rates

K1, HALFWAY = 10.0, 0.2                                                                          # the constants of the set "lab" in data/I3/two-limits


def runs(name="lab"):
    """The computed runs: [L] in mol/L and k_obs in 1e-4 / s."""
    return [(float(r["L_mol_per_L"]), float(r["k_obs_1e-4_per_s"])) for r in rows_of("two-limits", "runs.csv") if r["set"] == name]


def kobs(x, k1=K1, half=HALFWAY):
    """k_obs = k1 [L] / (half + [L]) with half = k-1 / k2."""
    return k1 * x / (half + x)


def eyring(barrier, kelvin):
    """The constant of a step of the first order in 1/s from its barrier in kJ/mol."""
    return KB * kelvin / PLANCK * math.exp(-barrier * 1000 / (GAS * kelvin))


BARRIERS = (("methyl to CO", 15, -66), ("acetyl to ethene", 17, -45), ("methyl to ethene", 19, -25))          # kcal/mol and Celsius, rix1996

# --- alkenes: free energy of formation at 298.16 K in kcal/mol, table 24 of kilpatrick1946

HEXENES = (("hex-1-ene", 20.80), ("(Z)-hex-2-ene", 19.18), ("(E)-hex-2-ene", 18.46), ("(Z)-hex-3-ene", 19.66), ("(E)-hex-3-ene", 18.86))
LOG_K = (-15.2491, -14.0549, -13.5291, -14.4094, -13.8262)                                      # table 28, in the same order


def mixture():
    w = [10 ** (k - max(LOG_K)) for k in LOG_K]
    return [x / sum(w) for x in w]


# two ethene to one but-1-ene, gases, 298.16 K: heats of table 18 and the constant of table 37
JOIN_HEAT = (0.280 - 2 * 12.496) * CAL
JOIN_FREE = -math.log(10) * 1.98719e-3 * 298.16 * 11.249 * CAL
JOIN_ENTROPY = (JOIN_HEAT - JOIN_FREE) / 298.16 * 1000


def check():
    assert shares((0,)) == {(): Fraction(1, 4), ("cis",): Fraction(1, 2), ("trans",): Fraction(1, 4)}
    assert shares((0,), "push") == {(): Fraction(1, 4), ("cis",): Fraction(3, 4)}
    assert shares((0, 2)) == {("trans",): Fraction(1, 2), ("cis", "cis"): Fraction(1, 2)}
    assert shares((0, 1)) == {("cis",): Fraction(1, 2), ("cis", "trans"): Fraction(1, 2)}
    assert all(abs(heavier(a) - b) < 5 for a, b in AXIAL.values()), [heavier(a) for a, _ in AXIAL.values()]
    m = mixture()
    assert [round(100 * x, 1) for x in m] == [1.0, 15.3, 51.2, 6.7, 25.8], m
    for (_, g), k in zip(HEXENES, LOG_K, strict=True):
        assert abs(-g / (math.log(10) * 1.98719e-3 * 298.16) - k) < 0.006
    assert round(JOIN_ENTROPY) == -131 and round(JOIN_HEAT) == -103, (JOIN_ENTROPY, JOIN_HEAT)
    assert round(kobs(2.0) / K1, 2) == 0.91 and round(kobs(0.02) / K1, 2) == 0.09
    for name, b, t in BARRIERS:
        k = eyring(b * CAL, t + 273.15)
        print(name, f"k = {k:.2e} 1/s, half-life {math.log(2) / k:.0f} s")
    print("one temperature, -25 C: ratio", round(eyring(15 * CAL, 248.15) / eyring(19 * CAL, 248.15)))
    table = {(r["marks_beside_the_acetyl_group"], r["story"], r["marks_seen_from_the_methyl_group"]): Fraction(r["share"]) for r in rows_of("label-shares", "shares.csv")}
    for name, marks in (("one", (0,)), ("two neighbours", (0, 1)), ("two opposite", (0, 2))):
        for story in ("walk", "push"):
            assert all(table[name, story, " and ".join(k) or "none"] == v for k, v in shares(marks, story).items())
    assert all(abs(k / kobs(x) - 1) < 0.1 for x, k in runs())
    print(throws())
    print("heavy carbon", [round(heavier(a)) for a, _ in AXIAL.values()])
    print("the numbers of I3, Chapter 8: checked", round(JOIN_HEAT, 1), round(JOIN_ENTROPY, 1), [round(100 * x, 1) for x in m])


if __name__ == "__main__":
    check()
