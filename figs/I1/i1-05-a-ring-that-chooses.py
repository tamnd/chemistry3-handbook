"""I1, Chapter 5, Section 5: the ring of Pedersen, five ions, the salt in the oil, the electride and the light carrier."""

import math

from _i1_05 import (
    ACROSS,
    FINE,
    HOLE,
    MARK,
    PULL,
    PUSH,
    STRUT,
    D,
    M,
    bar,
    card,
    cloud,
    ion,
    near,
    page,
    ringed,
    tex,
)
from chb.figlib import FULL, figure, photo
from chb.figlib import elements as el

COLOURS = "real"   # dark mode of the site keeps them
VIOLET = "#7A2A8C"
CARBON = {4: (2, 3, 2, 3), 5: (2,) * 5, 6: (2,) * 6}                           # the carbon atoms of the bridges
NAME = {4: "14-crown-4", 5: "15-crown-5", 6: "18-crown-6"}
assert all(sum(CARBON[n]) + n == int(NAME[n][:2]) for n in CARBON)


@figure("i1-05-pedersen-by-product", size=(FULL, 2.35), kind="story",
        alt="Four pictures. One: a dish with a few white threads, 0.4 percent. Two: a glass where the threads lie undissolved, and "
            "a glass with a sodium salt, where they are gone. Three: two half rings, and the word twice. Four: a closed ring of "
            "eighteen atoms with a sodium ion in its hole.")
def pedersen(c):
    page(c, FULL, 2.35)
    w = 3.2
    for i, words in enumerate((("a few white threads,", "0.4 percent"), ("a sodium salt makes", "them dissolve"), ("the molecule weighs", "twice as much"),
                               ("the sodium ion sits", "in the hole"))):
        x = 0.08 + i * (w + 0.17)
        card(c, x, 1.45, x + w, 5.85)
        for j, row in enumerate(words):
            c.text((x + w / 2, 0.95 - 0.52 * j), row, size=FINE)
        m = x + w / 2
        if i == 0:
            c.path([(x + 0.4, 3.6), (x + 0.65, 2.4), (x + w - 0.65, 2.4), (x + w - 0.4, 3.6)], fill="#CBD2DA", width=1.3, closed=True)
            for u, v, a in ((-0.7, 2.75, 0.25), (-0.1, 2.9, -0.2), (0.45, 2.7, 0.3), (-0.35, 3.2, 0.1), (0.35, 3.25, -0.15)):
                c.path([(m + u - 0.3, v), (m + u, v + a), (m + u + 0.35, v - 0.1)], color="white", width=2.2, smooth=True)
        if i == 1:
            for s, full in ((-0.75, False), (0.75, True)):
                c.polygon([(m + s - 0.52, 2.0), (m + s + 0.52, 2.0), (m + s + 0.52, 4.0), (m + s - 0.52, 4.0)], fill="#DCEBF5", color="none", width=0)
                c.path([(m + s - 0.55, 4.7), (m + s - 0.55, 1.97), (m + s + 0.55, 1.97), (m + s + 0.55, 4.7)], width=1.3)
                if not full:
                    for u, v in ((-0.2, 2.2), (0.1, 2.4), (0.0, 2.15)):
                        c.path([(m + s + u - 0.22, v), (m + s + u, v + 0.12), (m + s + u + 0.25, v - 0.05)], color="#64748B", width=1.5, smooth=True)
                else:
                    c.label((m + s, 5.2), r"\mathrm{Na^+}", pos="center", size=FINE)
        if i == 2:
            for s in (-1, 1):
                a0, a1 = (100, 260) if s < 0 else (-80, 80)
                c.arc((m + 0.28 * s, 3.65), 1.0, a0, a1, color="#43474D", width=2.6)
                for a in (a0 + 15, (a0 + a1) / 2, a1 - 15):
                    q = (m + 0.28 * s + _cos(a), 3.65 + _sin(a))
                    el.atom(c, q, "O", r=0.2, show="none")
            c.text((m, 3.65), "2 x", size="normalsize")
        if i == 3:
            ringed(c, m, 3.65, 0.93, CARBON[6], ball=0.24)
            ion(c, m, 3.65, "Na", 0.4)


def _cos(a):
    return math.cos(math.radians(a))


def _sin(a):
    return math.sin(math.radians(a))


@figure("i1-05-ring-and-five-balls", size=(FULL, 3.2), kind="structure",
        alt="Three rings from above, at one scale: 14-crown-4 with a hole of 1.2 to 1.5 angstrom, 15-crown-5 with 1.7 to 2.2, and "
            "18-crown-6 with 2.6 to 3.2. Under them five balls: lithium 1.36, sodium 1.94, potassium 2.66, rubidium 2.94 and "
            "caesium 3.34 angstrom across.")
def rings(c):
    page(c, FULL, 3.2)
    k = 0.55                                                                   # cm for one angstrom
    for n, x in ((4, 1.95), (5, 6.05), (6, 11.0)):
        low, high = HOLE[n]
        hole = (low + high) / 2
        r = k * (hole / 2 + 1.40)                                              # the oxygen atoms with 1.40 Å touch the hole
        ringed(c, x, 5.6, r, CARBON[n], ball=k * 1.40 * 0.98)
        c.circle((x, 5.6), k * hole / 2, color=PULL, width=1.4, dash="dashed")
        c.text((x, 3.05), STRUT + NAME[n], size=FINE)
        c.label((x, 2.5), rf"{low}\ \text{{to}}\ {high}\ \mathrm{{\AA}}", pos="center", size=FINE, color=PULL)
    for m, x in zip(M, (1.35, 3.95, 6.65, 9.4, 12.2), strict=True):
        ion(c, x - 0.45, 1.05, m, k * ACROSS[m] / 2, size=FINE)
        c.label((x - 0.45 + k * ACROSS[m] / 2, 1.05), f"{ACROSS[m]:.2f}", pos="right", gap=3, size=FINE)


@figure("i1-05-ring-in-gas-and-water", size=(0.95 * FULL, 2.5), kind="graph",
        alt="Two groups of five bars. Left, the ring in empty space: 375, 288, 205, 167 and 132 kilojoule per mole, falling from "
            "lithium to caesium. Right, in water, with lithium as 1: 1, 14, 47, 12 and 7, with a high top at potassium.")
def gas_and_water(c):
    page(c, 0.95 * FULL, 2.5)
    rows = {r["ion"]: r for r in D.read("ring.csv")}
    gas = [float(rows[m]["computed_gas_kcal"]) * D.CAL for m in M]
    logs = D.ring()
    water = [10 ** logs[m] for m in M]
    for x0, values, top, words, colour, printed in ((0.3, gas, 400, "in empty space, kJ/mol", PUSH, (375, 288, 205, 167, 132)),
                                                    (6.9, water, 50, "in water, lithium = 1", PULL, (1, 14, 47, 12, 7))):
        w, y0, k = 1.05, 0.8, 4.0 / top
        c.segment((x0, y0), (x0 + 5.5, y0), width=1.0)
        for i, (m, v) in enumerate(zip(M, values, strict=True)):
            x = x0 + 0.25 + i * w
            bar(c, x, y0, x + 0.74, y0 + k * v, colour, 1.0 if v == max(values) else 0.45)
            c.label((x + 0.37, y0), rf"\mathrm{{{m}}}", pos="below", gap=4, size=FINE)
            c.label((x + 0.37, y0 + k * v), near(v, printed[i], 0), pos="above", gap=3, size=FINE)
        c.text((x0 + 2.75, 5.9), words, size=FINE, color=colour)


@figure("i1-05-salt-in-oil", size=(0.95 * FULL, 2.7), kind="drawing",
        alt="Two test tubes with violet crystals under a liquid. Left, the liquid has no colour. Right, the liquid is purple. A large "
            "picture beside it shows a potassium ion in the hole of a crown, and close to it the violet permanganate ion.")
def oil(c):
    page(c, 0.95 * FULL, 2.7)
    for x, colour in ((1.3, "#F3F4F1"), (4.3, "#C79BD2")):
        body = [(x - 0.7, 6.5), (x - 0.7, 1.75), *[(x + 0.7 * _cos(a), 1.75 + 0.7 * _sin(a)) for a in range(180, 361, 12)], (x + 0.7, 6.5)]
        c.path([(x - 0.7, 5.6), *body[1:-1], (x + 0.7, 5.6)], closed=True, fill=colour, color="none", width=0)
        c.path(body, width=1.4)
        c.segment((x - 0.7, 5.6), (x + 0.7, 5.6), width=0.7, color="muted")
        for u, v in ((-0.25, 1.35), (0.05, 1.2), (0.3, 1.4), (0.0, 1.5)):
            c.polygon([(x + u - 0.13, v - 0.1), (x + u + 0.1, v - 0.13), (x + u + 0.14, v + 0.1), (x + u - 0.1, v + 0.12)], fill=VIOLET, width=0.5)
    c.text((1.3, 0.4), "without a crown", size=FINE)
    c.text((4.3, 0.4), "with a crown", size=FINE)
    c.circle((4.55, 4.4), 0.3, width=1.0)
    c.segment((4.72, 4.65), (6.3, 6.45), width=0.8)
    c.segment((4.72, 4.15), (6.3, 1.05), width=0.8)
    c.rounded_rect(6.3, 0.95, 12.7, 6.6, 0.2, fill="#FBF6FC", color="muted", width=1.0)
    ringed(c, 8.35, 4.2, 1.12, CARBON[6], ball=0.36)
    ion(c, 8.35, 4.2, "K", 0.62)
    m = (11.35, 3.6)
    for a in (90, 210, 330):
        el.atom(c, (m[0] + 0.62 * _cos(a), m[1] + 0.62 * _sin(a)), "O", r=0.36, show="none")
    c.circle(m, 0.42, fill=VIOLET, width=0.6)
    c.label((11.35, 5.0), tex("MnO4-"), pos="center", size=FINE)
    c.text((9.5, 1.5), "inside oxygen, outside like oil", size=FINE, pos="center")


@figure("i1-05-electride", size=(0.8 * FULL, 2.7), kind="crystal",
        alt="A flat piece of a crystal. Caesium ions, each between two crowns drawn as bars from the side, stand in rows. In the gaps "
            "between them sit blue clouds, the electrons, in the places where a salt has its negative ions.")
def electride(c):
    page(c, 0.8 * FULL, 2.7)
    for i in range(3):
        for j in range(3):
            x, y = 1.55 + 3.8 * i, 1.1 + 2.25 * j
            if (i + j) % 2 == 0:
                ion(c, x, y, "Cs", 0.48)
                for s in (-1, 1):
                    c.path([(x - 1.05, y + 0.72 * s + 0.1), (x - 0.63, y + 0.72 * s - 0.08), (x - 0.21, y + 0.72 * s + 0.1), (x + 0.21, y + 0.72 * s - 0.08),
                            (x + 0.63, y + 0.72 * s + 0.1), (x + 1.05, y + 0.72 * s - 0.08)], color="#43474D", width=2.4)
                    for u in (-0.63, 0.21, 1.05):
                        el.atom(c, (x + u, y + 0.72 * s - 0.08), "O", r=0.17, show="none")
            else:
                cloud(c, x, y, 0.78)


@figure("i1-05-why-lithium-in-a-battery", size=(0.95 * FULL, 2.3), kind="graph",
        alt="Five bars for the charge that one gram of each metal carries: lithium 3862, sodium 1166, potassium 685, rubidium 314 and "
            "caesium 202 milliampere-hours.")
def battery(c):
    page(c, 0.95 * FULL, 2.3)
    k = 10.0 / 4000
    c.text((1.0, 5.45), "charge of one gram, mAh", pos="right", gap=0, size=FINE)
    for i, m in enumerate(M):
        v, y = round(D.charge(m)), 4.3 - 0.97 * i
        assert v == D.PRINTED["mAh"][i]
        c.label((0.75, y + 0.32), rf"\mathrm{{{m}}}", pos="left", gap=0)
        bar(c, 1.0, y, 1.0 + k * v, y + 0.64, MARK, 1.0 if m == "Li" else 0.45)
        c.label((1.0 + k * v, y + 0.32), str(v), pos="right", gap=5, size=FINE)


@figure("i1-05-brine-and-rock", size=(0.9 * FULL, 3.3), kind="photograph",
        alt="A picture from a satellite. In a brown desert lie three groups of ponds with straight edges, white, pale blue, green and "
            "yellow. A bar shows five kilometres.")
def brine(c):
    page(c, 0.9 * FULL, 3.3)
    p = photo.show(c, photo.read("photos/atacama-lithium-ponds"), width=9.0, at=(0.05, 8.2), credit=False)
    c.text((9.3, 5.9), "salt water from", pos="right", gap=0, size=FINE)
    c.text((9.3, 5.4), "under the desert", pos="right", gap=0, size=FINE)
    c.text((9.3, 4.9), "dries in the sun", pos="right", gap=0, size=FINE)
    assert p.photo.unit == "km"
