"""I1, Chapter 5, Section 4: oxygen with one, two and four electrons more, and the solids that keep it or lose it."""

import math

from _i1_05 import (
    FINE,
    GOLD,
    MARK,
    PULL,
    PUSH,
    SIZE,
    STRUT,
    UP,
    D,
    bar,
    card,
    cross,
    ion,
    near,
    page,
    tex,
    tint,
)
from chb.figlib import FULL, figure
from chb.figlib import elements as el
from chb.figlib import physics as ph

COLOURS = "real"   # dark mode of the site keeps them
SOME = {(m, k): D.oxides(m).get(k) for m in ("Li", "Na", "K", "Rb") for k in ("peroxide", "superoxide", "both")}
GAIN = (24.6, 20.3)                       # kJ at 25 °C: the entropies of sodium's two reactions times 298.15 K
_s = D.table("S_cal")
_got = [298.15e-3 * (_s["Na2O(cr)"] + _s["O2(g)"] / 2 - _s["Na2O2(cr)"]), 298.15e-3 * (_s["Na2O2(cr)"] + _s["O2(g)"] - 2 * _s["NaO2(cr)"])]
assert max(abs(a - b) for a, b in zip(GAIN, _got, strict=True)) < 0.06, _got


@figure("i1-05-three-anions-of-oxygen", size=(FULL, 2.2), kind="particles",
        alt="Four pictures at one scale. The oxygen molecule, two atoms 1.21 angstrom apart. The superoxide ion, one electron more, 1.28. "
            "The peroxide ion, two electrons more, 1.49. Two oxide ions, four electrons more, each a large ball for itself.")
def anions(c):
    page(c, FULL, 2.2)
    k, y = 0.9, 3.4                                                            # cm for one angstrom
    for x, d, name, words, more in ((1.35, 1.21, r"\mathrm{O_2}", "oxygen", 0), (4.35, 1.28, r"\mathrm{O_2^{\,-}}", "superoxide", 1),
                                    (7.45, 1.49, r"\mathrm{O_2^{\,2-}}", "peroxide", 2)):
        for s in (-1, 1):
            el.atom(c, (x + s * k * d / 2, y), "O", r=0.62, show="none")
        c.segment((x - k * d / 2, y + 0.95), (x + k * d / 2, y + 0.95), width=1.0, arrow="<->")
        for s in (-1, 1):
            c.segment((x + s * k * d / 2, y + 0.7), (x + s * k * d / 2, y + 1.1), color="muted", width=0.7)
        c.label((x, y + 1.0), rf"{d}\ \mathrm{{\AA}}", pos="above", gap=3, size=FINE)
        c.label((x, 1.9), name, pos="center")
        c.text((x, 1.25), words, size=FINE)
        if more:
            c.label((x, 0.55), rf"+{more}\ \mathrm{{e^-}}", pos="center", size=FINE, color=PULL)
    for x in (10.55, 12.35):
        el.atom(c, (x, y), "O", r=0.82, show="none")
    c.text((11.45, y + 1.0), "no bond", pos="above", gap=3, size=FINE)
    c.label((11.45, 1.9), r"2\ \mathrm{O^{2-}}", pos="center")
    c.text((11.45, 1.25), "oxide", size=FINE)
    c.label((11.45, 0.55), r"+4\ \mathrm{e^-}", pos="center", size=FINE, color=PULL)
    for x in (2.85, 5.9, 9.0):
        c.arrow((x - 0.25, 1.9), (x + 0.25, 1.9), color="muted", width=1.2)


@figure("i1-05-three-oxides-map", size=(0.95 * FULL, 2.8), kind="graph",
        alt="Two groups of bars in kilojoule. Left, peroxide to oxide: lithium 36.4, sodium 96.7, potassium 132.6, rubidium 133.1, "
            "with a dashed line at 24.6. All four are higher than the line, lithium by little. Right, superoxide to peroxide: sodium 9.6, potassium 75.7, "
            "rubidium 85.4, with a dashed line at 20.3. Sodium stays under it.")
def oxides_map(c):
    page(c, 0.95 * FULL, 2.8)
    f = ph.Frame(c, (0, 10), (0, 150), box=(1.0, 1.35, 12.2, 6.2))
    f.axes("", r"\text{heat needed}", "", r"\mathrm{kJ}", xticks=[], yticks=(0, 50, 100, 150))
    for x0, kind, metals, line, words in ((0.4, "peroxide", ("Li", "Na", "K", "Rb"), GAIN[0], "peroxide to oxide"),
                                          (6.0, "superoxide", ("Na", "K", "Rb"), GAIN[1], "superoxide to peroxide")):
        for i, m in enumerate(metals):
            v = D.OXIDES[m, kind]
            assert abs(SOME[m, kind] - v) < 0.06
            a, b = f(x0 + 1.25 * i, 0), f(x0 + 1.25 * i + 0.85, v)
            bar(c, a[0], a[1], b[0], b[1], PUSH if v < 40 else MARK, 0.75)
            c.label(((a[0] + b[0]) / 2, b[1]), near(v, v, 1), pos="above", gap=4 if v > 25 else 11, size=FINE, halo=True)
            c.label(((a[0] + b[0]) / 2, a[1]), rf"\mathrm{{{m}}}", pos="below", gap=4, size=FINE)
        end = x0 + 1.25 * len(metals) - 0.2
        c.segment(f(x0 - 0.2, line), f(end, line), color=PULL, width=2.0, dash="dashed")
        c.text(((f(x0, 0)[0] + f(end, 0)[0]) / 2, 0.45), words, size=FINE)
    c.text(f(5.35, 141), "dashed: what the", pos="right", gap=0, size=FINE, color=PULL)
    c.text(f(5.35, 127), "entropy pays at 25 °C", pos="right", gap=0, size=FINE, color=PULL)


@figure("i1-05-large-with-large", size=(FULL, 2.75), kind="particles",
        alt="Two pairs of pictures at one scale. Left, beside a small lithium ion a large anion is exchanged for a smaller one, and the "
            "distance shrinks from 245 to 205 picometres, by 16 percent. Right, beside a large caesium ion the same exchange takes "
            "the distance from 354 to 314, by 11 percent.")
def large(c):
    page(c, FULL, 2.75)
    k, big, small = 0.62 / 100, 177, 137
    for x0, m in ((0.15, "Li"), (6.55, "Cs")):
        for y, r in ((5.7, big), (2.5, small)):
            d = SIZE[m] + r
            x = x0 + k * 177 + 0.05
            ion(c, x, y, m, k * SIZE[m])
            c.circle((x + k * d, y), k * r, fill=tint(el.colour("O"), 0.45 if r == big else 0.7), width=0.7)
            c.label((x + k * d + 0.15, y), "2-", pos="center", size=FINE)
            c.segment((x, y - k * 177 - 0.14), (x + k * d, y - k * 177 - 0.14), width=1.0, arrow="<->")
            c.label((x + k * d / 2, y - k * 177 - 0.14), rf"{d}\ \mathrm{{pm}}", pos="below", gap=2, size=FINE, halo=True)
        share = 40 / (SIZE[m] + big)
        c.text((x0 + 2.8, 0.25), f"{100 * share:.0f} percent closer", size=FINE, color=PUSH if m == "Li" else MARK)
        assert f"{100 * share:.0f}" == {"Li": "16", "Cs": "11"}[m]
        c.arrow((x0 + 5.2, 4.9), (x0 + 5.2, 3.3), color="muted", width=1.4)
    c.text((0.05, 0.05), STRUT, pos="right", size=FINE)


@figure("i1-05-mask-with-superoxide", size=(0.95 * FULL, 2.7), kind="drawing",
        alt="A scheme of a breathing set. A person wears a mask. A hose leads the breath with carbon dioxide to a closed canister "
            "marked KO2. From there the air with oxygen goes to a bag and by a second hose back to the mask.")
def mask(c):
    page(c, 0.95 * FULL, 2.7)
    c.path([(0.4, 0.3), (0.55, 1.4), (1.3, 1.85), (1.35, 2.5)], width=1.4, smooth=True)
    c.path([(3.1, 2.35), (3.15, 1.8), (3.9, 1.35), (4.05, 0.3)], width=1.4, smooth=True)
    c.circle((2.1, 3.9), 1.5, fill="#F3E3D3", width=1.3)
    c.path([(0.7, 4.45), (1.0, 5.4), (2.1, 5.85), (3.1, 5.4), (3.5, 4.5)], closed=True, fill="#E8B931", width=1.2, smooth=False)
    c.circle((2.5, 4.05), 0.09, fill="#1F2328")
    c.polygon([(2.45, 3.6), (3.6, 3.75), (3.95, 3.1), (3.45, 2.5), (2.6, 2.65)], fill="#6B7280", width=1.2)
    c.arrow((3.95, 3.35), (7.0, 4.75), color=PUSH, width=2.4)
    c.text((5.15, 4.95), "breath with " + "$" + tex("CO2") + "$", size=FINE, color=PUSH)
    c.rounded_rect(7.1, 3.5, 10.4, 6.1, 0.2, fill="#D5DBE1", width=1.4)
    c.text((8.75, 5.3), "closed canister")
    c.label((8.75, 4.4), tex("KO2"), pos="center")
    c.arrow((8.75, 3.4), (8.75, 2.75), color=MARK, width=2.4)
    c.path([(7.4, 2.6), (7.1, 1.6), (7.5, 0.6), (8.75, 0.35), (10.0, 0.6), (10.4, 1.6), (10.1, 2.6)], closed=True, fill="#E6F2EE", width=1.4, smooth=False)
    c.text((8.75, 1.65), "bag", size=FINE)
    c.arrow((7.0, 1.6), (3.9, 2.7), color=MARK, width=2.4)
    c.text((5.4, 1.35), "air with more " + "$" + tex("O2") + "$", size=FINE, color=MARK)
    c.text((10.75, 1.65), "not to scale", pos="right", gap=0, size=FINE)


@figure("i1-05-check-three-formulas", size=(0.95 * FULL, 1.85), kind="particles",
        alt="Four numbered cards with ions. 1: two lithium ions and one oxide ion, Li2O. 2: two sodium ions and one peroxide ion, Na2O2. "
            "3: a rubidium ion and a superoxide ion, RbO2. 4: a caesium ion with four charges and two oxide ions, CsO2.")
def formulas(c):
    page(c, 0.95 * FULL, 1.85)
    w = 3.0
    cards = (("Li", 2, 1, "2-", 1, "Li2O"), ("Na", 2, 1, "2-", 2, "Na2O2"), ("Rb", 1, 1, "-", 2, "RbO2"), ("Cs", 1, 4, "2-", 1, "CsO2"))
    for i, (m, n, q, charge, atoms, name) in enumerate(cards):
        x = 0.1 + i * (w + 0.2)
        card(c, x, 0.1, x + w, 4.55)
        c.circle((x + 0.45, 4.1), 0.28, fill=tint(GOLD, 0.6), width=0.8)
        c.label((x + 0.45, 4.1), str(i + 1), pos="center", size=FINE)
        c.label((x + w / 2, 0.6), tex(name), pos="center")
        r = {"Li": 0.36, "Na": 0.42, "Rb": 0.6, "Cs": 0.62}[m]
        spots = ((x + 0.62, 1.55), (x + 0.62, 2.95)) if n == 2 else ((x + 0.8, 2.3),)
        for p in spots:
            ion(c, *p, m, r, charge=q, size=FINE)
        if atoms == 2:
            for s in (-1, 1):
                el.atom(c, (x + 2.05 + 0.29 * s, 2.25), "O", r=0.4, show="none")
            c.label((x + 2.05, 2.7), rf"\mathrm{{O_2^{{\,{charge}}}}}", pos="above", gap=3, size=FINE)
        else:
            for p in ((x + 2.05, 2.25),) if m == "Li" else ((x + 2.2, 1.6), (x + 2.2, 2.95)):
                el.atom(c, p, "O", r=0.5, show="symbol", charge=-2, size=FINE)
    assert cross and math
    assert UP
