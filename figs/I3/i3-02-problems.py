"""I3, Chapter 2, the problems. fig:ctn-unknown, fig:ctn-other-list, fig:ctn-three-counts, fig:ctn-two-formulas."""

import math
from collections import Counter

from _i3 import (
    CARBON,
    GIFT,
    METAL,
    SHORE,
    bold,
    ce,
    page,
    panel,
    say,
    sheet,
)
from _i3_complex import Mol, draw, ring
from _i3_numbers import share, water_ions

from chb.figlib import FULL, figure, tint

COLOURS = "real"


def stool(third=None):
    """A metal with a ring above and three places below. third is "CO", "CH3" or None for the third place."""
    m = Mol().atom("M", (0, 0, 0))
    ring(m, 0, (0, 0, 1), 1.72, to_metal=True, start=90)
    for k, a in enumerate((80, 200, 320)):
        b, lean = math.radians(a), math.radians(-32)
        way = (math.cos(lean) * math.cos(b), math.cos(lean) * math.sin(b), math.sin(lean))
        if k < 2 or third == "CO":
            m.carbonyl(0, way, 1.8)
        elif third == "CH3":
            m.atom("C", tuple(2.05 * w for w in way), 0)
            here, p = len(m.atoms) - 1, m.atoms[-1][1]
            side = (-math.sin(b), math.cos(b), 0)
            up = (-math.sin(lean) * math.cos(b), -math.sin(lean) * math.sin(b), math.cos(lean))
            for t in (90, 210, 330):
                u, v = math.cos(math.radians(t)), math.sin(math.radians(t))
                m.atom("H", tuple(q + 0.36 * w + 1.03 * (u * s + v * z) for q, w, s, z in zip(p, way, side, up, strict=True)), here)
    return m


@figure("i3-02-problem-unknown-metal", size=(FULL, 2.4), aspect="auto", kind="molecule-3d",
        alt="Three pieces, each with a metal M under a flat ring that holds with five atoms. A has two carbon monoxide. B has two carbon monoxide and a methyl "
            "group. C has three carbon monoxide and the charge minus one.")
def unknown(c):
    page(c, FULL, 2.4)
    for k, (word, third, note) in enumerate((("A", None, "ring and two CO"), ("B", "CH3", r"ring, two CO, one $\mathrm{CH_3}$"), ("C", "CO", "ring and three CO"))):
        x = 2.25 + 4.48 * k
        panel(c, x - 2.15, 0.1, x + 2.15, 6.0)
        say(c, x - 1.85, 5.62, bold(word))
        draw(c, (x, 3.2), stool(third), 80, 18, 0.68, letters=("M",), size=0.9)
        if word == "C":
            for s, p in ((1, x - 1.92), (-1, x + 1.78)):
                c.path([(p + 0.14 * s, 5.2), (p, 5.2), (p, 1.05), (p + 0.14 * s, 1.05)], color="ink", width=1.0)
            c.label((x + 1.8, 5.27), "-", pos="right", gap=0)
        say(c, x, 0.5, note)


@figure("i3-02-problem-other-list", size=(FULL, 2.0), aspect="auto", kind="graph",
        alt="Bars for the totals of fourteen ions with six water. 13: 1, 14: 1, 15: 2, 16: 2, 17: 2, 18: 2, 19: 1, 20: 1, 21: 1, 22: 1. No number stands out.")
def other(c):
    page(c, FULL, 2.0)
    two, three = water_ions()
    whole = Counter([*two.values(), *three.values()])
    assert dict(whole) == {13: 1, 14: 1, 15: 2, 16: 2, 17: 2, 18: 2, 19: 1, 20: 1, 21: 1, 22: 1}
    x = lambda n: 1.7 + 1.08 * (n - 12)
    y = lambda k: 1.15 + 1.25 * k
    for k in (0, 1, 2):
        c.segment((1.1, y(k)), (13.2, y(k)), color="ink" if k == 0 else "light", width=0.9 if k == 0 else 0.7)
        say(c, 0.95, y(k), f"${k}$", pos="left")
    for n in range(12, 23):
        if whole[n]:
            c.polygon([(x(n) - 0.36, y(0)), (x(n) + 0.36, y(0)), (x(n) + 0.36, y(whole[n])), (x(n) - 0.36, y(whole[n]))], fill=tint(METAL, 0.45), color=METAL, width=1.2)
        say(c, x(n), 0.8, f"${n}$")
    say(c, 7.1, 0.3, "electron count")
    say(c, 0.2, 4.65, "number of ions", pos="right")


@figure("i3-02-problem-three-counts", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Three sheets for one complex, CpFe(CO)2CH3. First: iron 8, ring 5, two CO 4, methyl 1. Second: iron(II) 6, ring 6, two CO 4, methyl 2. Third: "
            "iron(I) 7, ring 6, two CO 4, methyl 1. Each has the total 18.")
def three(c):
    page(c, FULL, 1.95)
    for k, (word, metal, nums) in enumerate((("first", "iron", (8, 5, 4, 1)), ("second", "iron(II)", (6, 6, 4, 2)), ("third", "iron(I)", (7, 6, 4, 1)))):
        assert sum(nums) == 18
        rows = [(w, str(n)) for w, n in zip((metal, "ring", "two CO", r"$\mathrm{CH_3}$"), nums, strict=True)]
        sheet(c, 0.2 + 4.5 * k, 4.2, bold(word), rows, w=4.06, h=0.62, total="18")
    say(c, 6.73, 4.6, ce("CpFe(CO)2CH3"))


@figure("i3-02-problem-two-formulas", size=(FULL, 2.1), aspect="auto", kind="graph",
        alt="Four bars for the part of the metal in the mass. Rh4(CO)11 57.2 percent and Rh6(CO)16 57.9 percent. Os2(CO)9 60.1 percent and Os3(CO)12 62.9 percent. "
            "Each bar has an error of 0.4 to each side.")
def formulas(c):
    page(c, FULL, 2.1)
    x = lambda v: 3.35 + 1.15 * (v - 56)
    for v in range(56, 65):
        c.segment((x(v), 0.95), (x(v), 4.95), color="light", width=0.7)
        say(c, x(v), 0.65, f"${v}$")
    c.segment((x(56), 0.95), (x(64) + 0.3, 0.95), color="ink", width=0.9)
    say(c, x(60), 0.2, "metal in the mass, in percent")
    for k, (name, metal, n, co, shown) in enumerate((("Rh4(CO)11", "Rh", 4, 11, "57.2"), ("Rh6(CO)16", "Rh", 6, 16, "57.9"), ("Os2(CO)9", "Os", 2, 9, "60.1"), ("Os3(CO)12", "Os", 3, 12, "62.9"))):
        y = 4.5 - 0.92 * k - (0.12 if k > 1 else 0)
        v = share(metal, n, co)
        assert f"{v:.1f}" == shown
        hue = GIFT if metal == "Rh" else CARBON
        say(c, 0.2, y, ce(name), pos="right")
        c.segment((x(v - 0.4), y), (x(v + 0.4), y), color=hue, width=2.0)
        for e in (-0.4, 0.4):
            c.segment((x(v + e), y - 0.17), (x(v + e), y + 0.17), color=hue, width=2.0)
        c.circle((x(v), y), 0.12, fill=hue, color=hue, width=1.0)
        say(c, 2.85, y, shown, pos="left")
    c.segment((0.2, 3.13 - 0.02), (x(64) + 0.3, 3.11), color=SHORE, width=0.6)
