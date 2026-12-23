"""I1, Chapter 9, section 9.3: odd electrons, the brown gas in cold and warm water, cages with oxygen, and two redox maps."""

import math
import random

import _i1_03 as red
import numpy as np
from _i1_09 import (
    DATA,
    FINE,
    HEAT,
    MARK,
    STICK,
    N,
    P,
    ball_cage,
    ce,
    flat,
    page,
    tint,
)
from chb.figlib import FULL, figure, photo, table
from chb.figlib import elements as el

COLOURS = "real"   # dark mode of the site keeps them

NINE = 0.9 * FULL
BROWN = "#A0440E"


@figure("i1-09-odd-electron", size=(FULL, 2.0), kind="structure",
        alt="Three formulas with all outer electrons as dots. NO: a double bond, two lone pairs on oxygen, one lone pair and a single red "
            "dot on nitrogen. NO2: nitrogen with a double bond to one oxygen, a single bond to the other, and a single red dot. N2O4: two "
            "such units joined by a bond between the nitrogen atoms, and no dot by itself. In NO2 and N2O4 each nitrogen has a plus and each "
            "oxygen with a single bond has a minus.")
def odd(c):
    page(c, FULL, 2.0)
    y = 2.7
    n, o = r"\mathrm{N}", r"\mathrm{O}"
    flat(c, {"n": (0.9, y, n), "o": (2.1, y, o)}, [("n", "o", 2)], [("n", -90, 2), ("o", 60, 2), ("o", -60, 2)], size="Large", back=0.27)
    alone(c, (0.9, y), 90)
    c.label((1.5, 0.45), ce("NO"), pos="center", gap=0)
    x = 5.1
    flat(c, {"n": (x, y + 0.45, n), "a": (x - 1.05, y - 0.35, o), "b": (x + 1.05, y - 0.35, o)}, [("n", "a", 2), ("n", "b", 1)],
         [("a", 125, 2), ("a", -115, 2), ("b", 60, 2), ("b", -30, 2), ("b", -120, 2)], size="Large", back=0.27)
    alone(c, (x, y + 0.45), 90)
    charge(c, (x, y + 0.45), 38, "+")
    charge(c, (x + 1.05, y - 0.35), 15, "-")
    c.label((x, 0.45), ce("NO2"), pos="center", gap=0)
    x = 10.3
    s = 0.62
    atoms = {"n": (x - s, y, n), "m": (x + s, y, n), "a": (x - s - 0.75, y + 0.95, o), "b": (x - s - 0.75, y - 0.95, o),
             "c": (x + s + 0.75, y + 0.95, o), "d": (x + s + 0.75, y - 0.95, o)}
    flat(c, atoms, [("n", "m", 1), ("n", "a", 2), ("n", "b", 1), ("m", "c", 1), ("m", "d", 2)],
         [("a", 65, 2), ("a", 190, 2), ("b", 160, 2), ("b", -110, 2), ("b", -25, 2), ("c", 20, 2), ("c", 105, 2), ("c", 190, 2), ("d", -65, 2), ("d", 10, 2)],
         size="Large", back=0.27)
    c.segment((x - s + 0.27, y), (x + s - 0.27, y), color=MARK, width=2.4)
    for name, angle, sign in (("n", 62, "+"), ("m", 118, "+"), ("b", 206, "-"), ("c", 62, "-")):
        charge(c, atoms[name][:2], angle, sign)
    c.label((x, 0.45), ce("N2O4"), pos="center", gap=0)


def alone(c, at, angle):
    a = math.radians(angle)
    c.circle((at[0] + 0.34 * math.cos(a), at[1] + 0.34 * math.sin(a)), 0.085, fill="#DC2626", color="ink", width=0.5)


def charge(c, at, angle, sign):
    a = math.radians(angle)
    c.label((at[0] + 0.45 * math.cos(a), at[1] + 0.45 * math.sin(a)), sign, pos="center", gap=0, size=FINE)


def share(t):
    """The part of the molecules that are single, at t kelvin and 1 atm in all, from the heat and the entropy of the pair."""
    s = 2 * DATA.entropies()["NO2(g)"] - DATA.entropies()["N2O4(g)"]
    h = 2 * HEAT["NO2(g)"] - HEAT["N2O4(g)"]
    k = math.exp(-(1000 * h - t * s) / (8.314462 * t))
    x = (-k + math.sqrt(k * k + 4 * k)) / 2                              # x^2 / (1 - x) = K
    return x


def tube(c, x, y, w, h, colour, seed, singles, pairs, water=None, r=0.13):
    """A closed tube with the gas in it: single molecules and pairs at places that do not touch."""
    if water:
        c.rounded_rect(x - 0.55, y - 0.35, x + w + 0.55, y + 0.72 * h, 0.12, fill=water, color="muted", width=0.8)
    c.rounded_rect(x, y, x + w, y + h, 0.4 * w, fill=colour, color="ink", width=1.3)
    rng = random.Random(seed)
    placed = []
    for kind in ["pair"] * pairs + ["one"] * singles:
        for _ in range(6000):
            px, py = x + rng.uniform(0.42, w - 0.42), y + rng.uniform(0.45, h - 0.45)
            if all(math.dist((px, py), q) > (0.58 if kind == "one" and k == "one" else 0.68 if kind != k else 0.8) for *q, k in placed):
                break
        else:
            raise ValueError("no place left in the tube")
        placed.append((px, py, kind))
        turn = rng.uniform(0, 180)
        if kind == "one":
            single(c, (px, py), turn, r)
        else:
            t = math.radians(turn)
            u = 0.17 * np.array([math.cos(t), math.sin(t)])
            c.segment(np.array([px, py]) - u, np.array([px, py]) + u, color=STICK, width=1.2)
            single(c, np.array([px, py]) - u, turn + 180, r)
            single(c, np.array([px, py]) + u, turn, r)


def single(c, at, turn, r):
    """NO2 with its two oxygen atoms on the side `turn`."""
    for q in (-62, 62):
        a = math.radians(turn + q)
        el.atom(c, (at[0] + 0.21 * math.cos(a), at[1] + 0.21 * math.sin(a)), "O", r=0.8 * r, show="none")
    el.atom(c, at, "N", r=r, show="none")


@figure("i1-09-cold-pale-warm-brown", size=(NINE, 2.7), kind="particles",
        alt="Two closed tubes. Left, in ice water: the gas is pale, and most molecules are pairs of two joined units. Right, in warm water: "
            "the gas is brown, and most molecules are single, a blue ball with two red ones.")
def cold_warm(c):
    page(c, NINE, 2.7)
    assert share(273.15) < 0.25 and abs(share(333.15) - 0.7) < 0.01
    for x, colour, water, seed, one, two, words in ((1.9, tint(BROWN, 0.88), "#D5EAF8", 5, 2, 9, "ice water"), (8.1, tint(BROWN, 0.35), "#F8DDD3", 6, 12, 4, "warm water")):
        assert one + 2 * two == 20
        tube(c, x, 1.15, 2.6, 5.45, colour, seed, one, two, water)
        c.text((x + 1.3, 0.35), words, pos="center", gap=0, size="small")
    rng = random.Random(2)
    for i in range(7):
        a, b = (1.6 + 0.06 * (i % 2) if i < 4 else 4.8 - 0.06 * (i % 2)), 1.25 + 0.85 * (i % 4) + rng.uniform(0, 0.2)
        c.rounded_rect(a - 0.17, b - 0.15, a + 0.17, b + 0.17, 0.05, fill="white", color="#7AA7C7", width=0.8)
    c.arrow((5.35, 4.9), (7.2, 4.9), color="#DC2626", width=2.0)
    c.arrow((7.2, 2.4), (5.35, 2.4), color="#2563EB", width=2.0)
    c.text((6.28, 5.1), "heat in", pos="above", gap=2, size=FINE, color="#DC2626")
    c.text((6.28, 2.6), "heat out", pos="above", gap=2, size=FINE, color="#2563EB")


@figure("i1-09-brown-over-a-city", size=(0.85 * FULL, 3.1), kind="photograph",
        alt="A colour photograph from the air. High office towers and a wide city below them stand in a thick haze, reddish brown in this "
            "old slide, that hides the far streets and the sky.")
def city(c):
    photo.show(c, photo.read("photos/smog-los-angeles-1973"), 2.54 * 0.85 * FULL - 0.1, bar=False, credit=False)


@figure("i1-09-cages-of-oxide", size=(FULL, 2.7), kind="molecule-3d",
        alt="Three cages seen from the same side. P4: four orange balls with six sticks. P4O6: the four orange balls stand farther apart, and "
            "in each of the six edges sits a red ball. P4O10: the same with one more red ball on the outside of each orange one.")
def cages(c):
    page(c, FULL, 2.7)
    for x, kind, name in ((1.75, "P4", "P4"), (5.75, "P4O6", "P4O6"), (10.55, "P4O10", "P4O10")):
        ball_cage(c, (x, 3.75), 0.0112, kind, rp=0.36, ro=0.25, turn=20, tilt=14, stick=2.4)
        c.label((x, 0.4), ce(name), pos="center", gap=0)


@figure("i1-09-oxides-on-a-line", size=(FULL, 2.6), kind="drawing",
        alt="A line of oxidation numbers from minus 3 to plus 5. Above it nitrogen with a species at every number: NH3, N2H4, NH2OH, N2, "
            "N2O, NO, HNO2, NO2, HNO3. Below it phosphorus with full cards only at four numbers: PH3, P4, P4O6 with H3PO3, and P4O10 with "
            "H3PO4.")
def on_a_line(c):
    page(c, FULL, 2.6)
    x0, dx, y = 1.55, 1.4, 3.3
    c.segment((x0 - 0.65, y), (x0 + 8 * dx + 0.65, y), width=1.4)
    above = {-3: "NH3", -2: "N2H4", -1: "NH2OH", 0: "N2", 1: "N2O", 2: "NO", 3: "HNO2", 4: "NO2", 5: "HNO3"}
    below = {-3: ("PH3",), 0: ("P4",), 3: ("P4O6", "H3PO3"), 5: ("P4O10", "H3PO4")}
    for z in range(-3, 6):
        x = x0 + dx * (z + 3)
        c.rounded_rect(x - 0.36, y - 0.25, x + 0.36, y + 0.25, 0.08, fill="white", color="muted", width=0.6)
        c.label((x, y), "0" if z == 0 else f"{'+' if z > 0 else '-'}{abs(z)}", pos="center", gap=0, size="small")
        c.segment((x, y + 0.25), (x, y + 1.05), color=N, width=1.2)
        c.rounded_rect(x - 0.66, y + 1.05, x + 0.66, y + 1.8, 0.1, fill=tint(N, 0.8), color=N, width=0.9)
        c.label((x, y + 1.42), ce(above[z]), pos="center", gap=0, size="small")
        if z in below:
            c.segment((x, y - 0.25), (x, y - 1.05), color="#B45309", width=1.2)
            low = y - 1.05 - 0.72 * len(below[z])
            c.rounded_rect(x - 0.66, low, x + 0.66, y - 1.05, 0.1, fill=tint(P, 0.7), color="#B45309", width=0.9)
            for i, s in enumerate(below[z]):
                c.label((x, y - 1.4 - 0.72 * i), ce(s), pos="center", gap=0, size="small")
    c.text((0.05, y + 2.3), "nitrogen", pos="right", gap=0, size="small")
    c.text((0.05, 0.35), "phosphorus", pos="right", gap=0, size="small")


@figure("i1-09-two-maps-n-and-p", size=(FULL, 3.3), kind="graph",
        alt="A graph of the height in volts over the oxidation number from minus 3 to plus 5, in acid. Nitrogen starts at minus 0.82, goes "
            "through 0 at the element and climbs to 6.25 at nitrate. Phosphorus starts at plus 0.14, goes through 0 and falls to minus 2.01 "
            "at phosphoric acid.")
def two_maps(c):
    page(c, FULL, 3.3)
    f = red.frame(c, (1.0, 0.95, 10.9, 7.6), (-3, 5), (-3, 7), [-2, 0, 2, 4, 6], xat=-3, name="", yname="")
    c.label((1.25, 7.98), r"\text{height (V)}", pos="right", gap=0, size=FINE)
    c.text((10.75, 0.18), "oxidation number", pos="left", gap=0, size=FINE)
    nitrogen, phosphorus = red.MAPS["N", "acid"], red.MAPS["P", "acid"]
    shown = [q for q in nitrogen if q[1] in ("NH4+", "N2", "N2O", "NO", "HNO2", "NO3-", "N2H5+")]
    assert len(shown) == 7, nitrogen
    red.trace(f, [(z, h) for z, _, h in shown], color="#2563EB", width=1.8)
    names = {"NH4+": (-0.82, "below right"), "N2H5+": (0.43, "above"), "N2": (0, "below right"), "N2O": (1.77, "above left"), "NO": (3.36, "above left"),
             "HNO2": (4.39, "above left"), "NO3-": (6.25, "above left")}
    for z, s, h in shown:
        red.near(h, names[s][0], 2, 0.02)
        red.dot(f, z, h, rf"{red.tex(s)}", pos=names[s][1], color="#2563EB", r=3.0)
    ends = [q for q in phosphorus if q[0] in (-3, 0, 5)]
    assert [round(h, 2) for _, _, h in ends] == [0.14, 0.0, -2.01], phosphorus
    red.trace(f, [(z, h) for z, _, h in ends], color="#B45309", width=1.8)
    red.dot(f, -3, ends[0][2], ce("PH3"), pos="above right", color="#B45309", r=3.0)
    red.dot(f, 5, ends[2][2], ce("H3PO4"), pos="below left", color="#B45309", r=3.0)
    red.dot(f, 0, 0, r"\mathrm{P}", pos="above", color="#B45309", r=3.0)
    c.arrow(f(5, 0) + (0.55, 0), f(5, 6.25) + (0.55, 0), color="#2563EB", width=1.6)
    c.arrow(f(5, 0) + (0.55, 0), f(5, -2.01) + (0.55, 0), color="#B45309", width=1.6)
    c.label(f(5, 3.1) + (0.55, 0), r"+6.25", pos="right", gap=4, color="#2563EB", size="small")
    c.label(f(5, -1.0) + (0.55, 0), r"-2.01", pos="right", gap=4, color="#B45309", size="small")


@figure("i1-09-check-odd-count", size=(0.85 * FULL, 1.95), kind="drawing",
        alt="A table with five molecules, N2O, NO, NO2, N2O4 and CO2, and an empty cell beside each for the number of its outer electrons.")
def odd_count(c):
    outer = {"N2O": 16, "NO": 11, "NO2": 17, "N2O4": 34, "CO2": 16}
    group = {"N": 5, "O": 6, "C": 4}
    count = {"N2O": 2 * group["N"] + 6, "NO": 5 + 6, "NO2": 5 + 12, "N2O4": 10 + 24, "CO2": 4 + 12}
    assert count == outer and [s for s, n in outer.items() if n % 2] == ["NO", "NO2"]
    table.Table(c, [["", "", ""] for _ in outer], at=(0, 0), head=["electrons of all atoms", "sum", "odd?"], left=[f"${ce(s)}$" for s in outer],
                widths=[4.4, 1.6, 1.6], height=0.66)
    for x in (4.4, 6.0):
        c.segment((x, 0), (x, -6 * 0.66), color="muted", width=0.5)
    for i in range(1, 5):
        c.segment((0, -0.66 * (i + 1)), (7.6, -0.66 * (i + 1)), color="light", width=0.5)
