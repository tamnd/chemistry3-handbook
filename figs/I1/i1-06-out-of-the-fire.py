"""I1, Chapter 6, Section 3: the round of the lime, the test with the scale, four lines of Gibbs energy, the small ion that pulls, cement, mortar and gypsum."""

import itertools

from _i1_06 import (CATION, DOWN, FULL, HEAT, MARK, METALS, NARROW, PUSH, RADIUS, STONE, STRUT, UP, WRONG, ball, frame,
                    hooks, page, sulfate, tint, water, words)

from chb.figlib import chem as ch
from chb.figlib import figure

HEATS = (178.3, -65.2, -113.2)                                                        # kJ/mol: burning, slaking, hardening, wagman1982
GAS, SLAKED = "#8C9096", "#D9E6EE"
STRONG = {"Mg": "#3F7F3E", "Ca": "#8A3FA0", "Sr": "#2F62AE", "Ba": "#A3362B"}           # the same colours, dark enough for a line
energy = lambda m, t: HEAT[m][0] - t * HEAT[m][1] / 1000                              # kJ/mol, with constant heat and entropy


def lump(c, x, y, k, fill, seed=0):
    pts = [(-1.0, -0.6), (-0.9, 0.25), (-0.35, 0.7), (0.4, 0.6), (0.95, 0.15), (0.85, -0.55), (0.1, -0.75)]
    c.polygon([(x + k * u, y + k * v * (1 + 0.08 * ((i + seed) % 3))) for i, (u, v) in enumerate(pts)], fill=fill, width=1.1)
    c.path([(x - 0.35 * k, y + 0.7 * k), (x - 0.1 * k, y + 0.1 * k), (x + 0.85 * k, y - 0.3 * k)], color="muted", width=0.8)
    c.segment((x - 0.1 * k, y + 0.1 * k), (x - 0.4 * k, y - 0.5 * k), color="muted", width=0.8)


@figure("i1-06-lime-cycle", size=(FULL, 2.9), kind="story",
        alt="Three stations in a ring. Limestone, CaCO3, becomes lime, CaO: +178.3 kJ/mol, and carbon dioxide goes out. Lime becomes slaked lime, Ca(OH)2: -65.2 kJ/mol, and "
            "water comes in. Slaked lime becomes limestone again: -113.2 kJ/mol, carbon dioxide comes in and water goes out.")
def cycle(c):
    page(c, FULL, 2.9)
    lump(c, 1.5, 1.95, 1.0, STONE)
    words(c, 0.4, 0.8, ("limestone", r"$\mathrm{CaCO_3}$"), size="")
    lump(c, 6.8, 5.95, 0.85, "#FFFFFF", 1)
    words(c, 7.85, 6.45, ("lime", r"$\mathrm{CaO}$"), size="")
    c.path([(10.7, 1.3), (11.2, 1.85), (11.75, 2.35), (12.15, 2.45), (12.6, 2.05), (13.2, 1.3)], closed=True, fill=SLAKED, width=1.1)
    for u, v in ((11.6, 1.6), (12.0, 2.0), (12.4, 1.6), (11.9, 1.5), (12.7, 1.5)):
        c.circle((u, v), 0.03, n=10, fill="muted", color=None)
    words(c, 10.7, 0.8, ("slaked lime", r"$\mathrm{Ca(OH)_2}$"), size="")
    c.arrow((2.2, 3.0), (5.5, 5.55), width=3, color=UP)
    c.arrow((8.1, 5.15), (11.2, 2.85), width=3, color=DOWN)
    c.arrow((10.3, 1.75), (2.95, 1.75), width=3, color=DOWN)
    c.label((3.7, 4.35), "+178.3", pos="above left", gap=5, color=UP)
    c.label((9.85, 4.0), "-65.2", pos="above right", gap=5, color=DOWN)
    c.label((6.6, 1.75), "-113.2", pos="below", gap=6, color=DOWN)
    c.text((4.7, 3.3), STRUT + "in the fire", size="footnotesize", color="muted")
    c.text((8.3, 3.3), STRUT + "with water", size="footnotesize", color="muted")
    c.text((6.6, 2.1), STRUT + "in the air", size="footnotesize", color="muted")
    for p, q, w, pos, gas in (((2.5, 4.5), (1.5, 5.4), r"\mathrm{CO_2}\ \text{goes out}", "above", 1), ((12.6, 5.2), (11.1, 4.0), r"\mathrm{H_2O}\ \text{comes in}", None, 0),
                              ((9.3, 0.45), (8.7, 1.5), r"\mathrm{CO_2}\ \text{comes in}", None, 1), ((4.5, 1.5), (3.9, 0.5), r"\mathrm{H_2O}\ \text{goes out}", None, 0)):
        c.arrow(p, q, width=1.8, color=GAS if gas else "#4F86C6")
        if pos:
            c.label(q, w, pos=pos, gap=3, size="footnotesize")
        elif p[1] > 4:
            c.label(p, w, pos="above", gap=3, size="footnotesize")
        else:
            c.label(p if p[1] < 1 else q, w, pos="left" if p[1] < 1 else "right", gap=4, size="footnotesize")
    c.text((0.1, 7.05), STRUT + "in kJ/mol", pos="right", gap=0, size="footnotesize", color="muted")


@figure("i1-06-misconception-lime-burns", size=(FULL, 2.4), kind="drawing",
        alt="Left, marked wrong: a stone over a flame, with arrows of oxygen into it. Right, marked right: a bar of 100 g of limestone, and beside it 56 g of lime and 44 g of "
            "carbon dioxide that goes away.")
def burns(c):
    w, h, mid = 2.54 * FULL, 2.54 * 2.4, 5.0
    page(c, FULL, 2.4)
    hooks(c, w, h, mid)
    lump(c, 2.5, 2.9, 0.95, STONE)
    for x, k in ((1.85, 0.8), (2.5, 1.05), (3.15, 0.8)):
        c.polygon([(x - 0.26 * k, 0.95), (x - 0.3 * k, 1.3), (x, 0.95 + 1.05 * k), (x + 0.3 * k, 1.3), (x + 0.26 * k, 0.95)], fill="#F2A03D", color="#C2410C", width=0.9)
    for x, s in ((0.95, 1), (4.05, -1)):
        c.arrow((x, 4.55), (x + 0.75 * s, 3.7), color=WRONG, width=2.2)
        c.label((x, 4.55), r"\mathrm{O_2}", pos="above", gap=3, color=WRONG)
    c.text((2.5, 0.5), STRUT + "oxygen goes in, the stone burns", size="footnotesize", color=WRONG)
    x0, y0, k = mid + 0.75, 0.95, 0.037
    c.segment((x0 - 0.2, y0), (x0 + 6.0, y0), width=1.0)
    c.polygon([(x0, y0), (x0 + 1.5, y0), (x0 + 1.5, y0 + 100 * k), (x0, y0 + 100 * k)], fill=STONE, width=0.9)
    c.arrow((x0 + 1.85, y0 + 1.8), (x0 + 2.85, y0 + 1.8), width=2)
    a = x0 + 3.2
    c.polygon([(a, y0), (a + 1.5, y0), (a + 1.5, y0 + 56 * k), (a, y0 + 56 * k)], fill="#FFFFFF", width=0.9)
    c.polygon([(a, y0 + 56 * k), (a + 1.5, y0 + 56 * k), (a + 1.5, y0 + 100 * k), (a, y0 + 100 * k)], fill=tint(GAS, 0.75), color=GAS, width=0.9, dash="dashed")
    c.label((x0 + 0.75, y0 + 50 * k), r"\qty{100}{g}", pos="center")
    c.label((a + 0.75, y0 + 28 * k), r"\qty{56}{g}", pos="center")
    c.label((a + 0.75, y0 + 78 * k), r"\qty{44}{g}", pos="center")
    c.arrow((a + 1.6, y0 + 78 * k), (a + 2.9, y0 + 100 * k), color=GAS, width=2)
    c.label((a + 2.45, y0 + 72 * k), r"\mathrm{CO_2}", pos="center")
    c.text((x0 + 0.75, 0.55), STRUT + "limestone", size="footnotesize")
    c.text((a + 0.75, 0.55), STRUT + "lime", size="footnotesize")


@figure("i1-06-where-the-gas-wins", size=(FULL, 3.1), kind="graph",
        alt="A graph of the change in Gibbs energy over the temperature, from 298 to 1800 K. Four lines go down, nearly parallel. They cross zero at 575 K for magnesium "
            "carbonate, 1110 K for calcium carbonate, 1372 K for strontium carbonate and 1565 K for barium carbonate. Under zero the gas goes out.")
def gas_wins(c):
    page(c, FULL, 3.1)
    X, Y = frame(c, 1.35, 1.35, 11.0, 7.2, (250, 1800), (-125, 240), (400, 800, 1200, 1600), (-100, 0, 100, 200), xname="temperature (K)",
                 yname=r"$\Delta G$ (kJ/mol)", yl=["-100", "0", "+100", "+200"])
    c.polygon([(X(250), Y(-125)), (X(1800), Y(-125)), (X(1800), Y(0)), (X(250), Y(0))], fill=tint(MARK, 0.9), color=None)
    c.segment((X(250), Y(0)), (X(1800), Y(0)), width=1.1)
    for m in METALS:
        zero = 1000 * HEAT[m][0] / HEAT[m][1]
        end = min(1800, 1000 * (HEAT[m][0] + 122) / HEAT[m][1])
        c.segment((X(298), Y(energy(m, 298))), (X(end), Y(energy(m, end))), color=STRONG[m], width=2.3)
        c.circle((X(zero), Y(0)), 0.09, n=24, fill="white", color=STRONG[m], width=1.3)
        c.label((X(zero), Y(0)), f"{zero:.0f}", pos="above right", gap=4, color=STRONG[m], size="footnotesize")
        mid = (HEAT[m][0] - 62) * 1000 / HEAT[m][1]
        c.label((X(mid), Y(62)), rf"\mathrm{{{m}}}", pos="above right", gap=4, color=STRONG[m])
    words(c, 1.6, Y(-60), ("under zero the gas goes out",), color=MARK)
    words(c, 11.25, 6.6, (r"$\mathrm{MCO_3}$", r"$\to \mathrm{MO + CO_2}$", "", "with 1 bar", "of the gas"), color="muted")


@figure("i1-06-small-cation-pulls", size=(FULL, 2.5), kind="drawing",
        alt="Two pairs to one scale. Left, a small magnesium ion touches one oxygen of a carbonate ion, and the electrons of this oxygen bulge towards it; the bond from this "
            "oxygen to the carbon is drawn thin. Right, a large barium ion touches the oxygen from farther off, and the bulge is small.")
def pulls(c):
    page(c, FULL, 2.5)
    k, ox = 0.0069, 137
    for x0, m, bulge in ((1.55, "Mg", 0.62), (7.95, "Ba", 0.2)):
        x, y = x0, 3.35
        ends = [(x + 129 * k, y)] + [(x - 64.5 * k, y + s * 111.7 * k) for s in (-1, 1)]
        d = (129 + ox + RADIUS[m]) * k
        for p in ends[1:]:
            c.circle(p, ox * k, n=72, fill=tint("#E58A80", 0.72), color="#B4554A", width=0.8)
        o = ends[0]
        r = ox * k
        c.circle(o, r, n=72, fill=tint("#E58A80", 0.72), color="#B4554A", width=0.8)
        c.circle((x + d, y), RADIUS[m] * k, n=72, fill=tint(CATION[m], 0.25), color="ink", width=0.9)
        c.path([(o[0] - 0.1, y - 0.42), (o[0] + 0.45 * r, y - 0.36), (o[0] + 0.9 * r, y - 0.16 - 0.1 * bulge), (o[0] + 0.98 * r, y),
                (o[0] + 0.9 * r, y + 0.16 + 0.1 * bulge), (o[0] + 0.45 * r, y + 0.36), (o[0] - 0.1, y + 0.42), (o[0] - 0.35 + 0.25 * bulge, y)], closed=True,
               fill=tint("#4F86C6", 0.35 if bulge > 0.5 else 0.72), color="#4F86C6", width=0.8, smooth=True)
        c.segment((x, y), o, width=1.0 if bulge > 0.5 else 3.0, dash="dashed" if bulge > 0.5 else "solid")
        for p in ends[1:]:
            c.segment((x, y), p, width=3.0)
        c.circle((x, y), 0.2, n=30, fill="#8C9096", width=0.8)
        for p in ends:
            c.circle(p, 0.2, n=30, fill="#D9695D", width=0.8)
        c.label((x + d, y), rf"\mathrm{{{m}^{{2+}}}}", pos="center", size="footnotesize")
        c.arrow((o[0] + 0.05, y + 0.62), (o[0] + 0.05 + (0.95 if bulge > 0.5 else 0.45), y + 0.62), color="#2F62AE", width=2.4 if bulge > 0.5 else 1.3)
        low = y - 1.55
        c.segment((o[0], y - 0.25), (o[0], low - 0.1), color="muted", width=0.6, dash="dashed")
        c.segment((x + d, y - RADIUS[m] * k), (x + d, low - 0.1), color="muted", width=0.6, dash="dashed")
        c.arrow((o[0], low), (x + d, low), both=True, width=0.9)
        c.text(((o[0] + x + d) / 2, low - 0.28), STRUT + f"{ox + RADIUS[m]} pm", size="footnotesize")
        c.text((x + 0.5 * d, 0.65), STRUT + ("close: a strong pull, a weak bond" if bulge > 0.5 else "farther off: a weaker pull"), size="footnotesize", color=MARK)
    c.text((0.1, 6.0), STRUT + "blue: electrons of one oxygen atom, a sketch", pos="right", gap=0, size="footnotesize", color="#2F62AE")


@figure("i1-06-cement-and-carbon", size=(FULL, 2.4), kind="graph",
        alt="Top: a hundred small squares for all carbon dioxide that people make, and up to 8 of them are cement. Bottom: a bar for the cement in three parts: 50 percent from the "
            "stone, 40 percent from the fuel and 10 percent from the rest.")
def cement(c):
    page(c, FULL, 2.4)
    s = 0.255
    for i in range(100):
        x, y = 0.3 + s * (i // 4), 5.2 - s * (i % 4)
        c.polygon([(x, y), (x + 0.85 * s, y), (x + 0.85 * s, y + 0.85 * s), (x, y + 0.85 * s)], fill=PUSH if i < 8 else "#D7DADD", color=None)
    words(c, 7.0, 5.15, ("all carbon dioxide that people make,", "and in red the cement: up to 8 of 100"))
    x0, x1, y0, y1 = 0.3, 13.2, 1.0, 2.45
    c.segment((0.3, 4.4), (x0, y1), color=PUSH, width=0.7)
    c.segment((0.3 + 2 * s, 4.4), (x1, y1), color=PUSH, width=0.7)
    at = 0
    for share, name, fill in ((50, "from the stone", STONE), (40, "from the fuel", "#F6C58A"), (10, "rest", "#E3E6E9")):
        a, b = (x0 + (x1 - x0) * v / 100 for v in (at, at + share))
        c.polygon([(a, y0), (b, y0), (b, y1), (a, y1)], fill=fill, width=0.9)
        c.label(((a + b) / 2, (y0 + y1) / 2 + 0.25), rf"{share}\,\%", pos="center", size="large" if share > 10 else "")
        c.text(((a + b) / 2, (y0 + y1) / 2 - 0.35), STRUT + name, size="footnotesize")
        at += share
    c.label(((x0 + x1) / 2 - 3.2, 0.5), r"\mathrm{CaCO_3 \to CaO + CO_2}", pos="center", size="footnotesize")
    c.text((x0 + 0.7 * (x1 - x0), 0.5), STRUT + "better kilns can shrink this part", size="footnotesize", color="muted")


@figure("i1-06-mortar-takes-it-back", size=(FULL, 2.5), kind="story",
        alt="Three times the same joint between two bricks, with the air on its left side. Fresh: the whole joint is slaked lime. Later: a rim of stone on the side of the air. "
            "Much later: the stone reaches far inside, and a rest of slaked lime is left. Carbon dioxide goes in and water comes out.")
def mortar(c):
    page(c, FULL, 2.5)
    for i, (name, deep) in enumerate((("fresh", 0), ("later", 0.32), ("much later", 0.78))):
        x0 = 0.95 + 4.4 * i
        x1, a, b = x0 + 2.95, 2.1, 3.7
        for lo, hi in ((0.95, a), (b, 4.85)):
            c.polygon([(x0, lo), (x1, lo), (x1, hi), (x0, hi)], fill="#D98B6A", width=0.9)
        c.polygon([(x0, a), (x1, a), (x1, b), (x0, b)], fill=SLAKED, width=0.9)
        if deep:
            e = x0 + deep * (x1 - x0)
            c.polygon([(x0, a), (e, a), (e + 0.12, a + 0.5), (e - 0.05, a + 1.0), (e + 0.1, b), (x0, b)], fill="#BDB49C", width=0.9)
        for j in range(16):
            c.circle((x0 + 0.18 + 0.178 * j, a + 0.25 + 0.27 * ((3 * j) % 5)), 0.045, n=10, fill="muted", color=None)
        c.arrow((x0 - 0.8, b - 0.35), (x0 + 0.12, b - 0.35), color=GAS, width=2)
        if deep:
            c.arrow((x0 - 0.05, a + 0.35), (x0 - 0.8, a + 0.35), color="#4F86C6", width=1.6)
        c.text(((x0 + x1) / 2, 0.55), STRUT + name)
        c.text(((x0 + x1) / 2, 1.5), STRUT + "brick", size="footnotesize")
        c.label((x0 - 0.42, b - 0.33), r"\mathrm{CO_2}", pos="above", gap=3, size="footnotesize")
        if deep:
            c.label((x0 - 0.42, a + 0.33), r"\mathrm{H_2O}", pos="below", gap=3, size="footnotesize")
    c.polygon([(1.0, 5.4), (1.6, 5.4), (1.6, 5.8), (1.0, 5.8)], fill=SLAKED, width=0.8)
    c.label((1.7, 5.6), r"\text{slaked lime, }\mathrm{Ca(OH)_2}", pos="right", gap=0, size="footnotesize")
    c.polygon([(6.2, 5.4), (6.8, 5.4), (6.8, 5.8), (6.2, 5.8)], fill="#BDB49C", width=0.8)
    c.label((6.9, 5.6), r"\text{stone, }\mathrm{CaCO_3}", pos="right", gap=0, size="footnotesize")
    c.text((10.2, 5.6), STRUT + "dots: sand", pos="right", gap=0, size="footnotesize")


@figure("i1-06-three-views-gypsum", panels=3, size=(FULL, 2.4), kind="three-views",
        alt="What you see: a white wall of plaster with a trowel. What the particles do: layers of calcium and sulfate ions with a double sheet of water molecules between them. "
            "What the symbols say: CaSO4 times 2 H2O, which loses three quarters of its water by heat and takes it back.")
def gypsum(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.4)
    see.polygon([(0.8, 0.9), (9.2, 0.9), (9.2, 8.5), (0.8, 8.5)], fill="#D98B6A", width=0.9)
    for i in range(6):
        see.segment((0.8, 0.9 + 1.27 * i), (9.2, 0.9 + 1.27 * i), width=0.7, color="#8A4B33")
        for j in range(4):
            x = 2.2 + 2.2 * j - (1.1 if i % 2 else 0)
            if 0.8 < x < 9.2:
                see.segment((x, 0.9 + 1.27 * i), (x, min(8.5, 2.17 + 1.27 * i)), width=0.7, color="#8A4B33")
    see.polygon([(0.8, 2.4), (2.6, 2.0), (4.4, 2.9), (6.4, 2.3), (7.6, 3.4), (9.2, 3.2), (9.2, 8.5), (0.8, 8.5)], fill="#FBFAF6", width=0.9)
    for y in (4.9, 6.1, 7.4):
        see.path([(2.0, y), (3.6, y + 0.35), (5.2, y + 0.1)], color="light", width=1.2)
    see.polygon([(5.6, 4.3), (8.9, 5.5), (8.0, 7.5), (4.9, 6.2)], fill="#C9D2DB", width=0.9)
    see.segment((6.9, 5.9), (8.4, 4.0), width=4.5, color="#8A5A2B")
    for y0 in (0.75, 6.2):
        for i in range(4):
            x = 1.45 + 2.35 * i
            up = i % 2
            sulfate(do, x, y0 + (0.5 if up else 1.85), 0.52, 45 if up else 20)
            ball(do, x, y0 + (1.85 if up else 0.5), 0.56, r"Ca^{2+}", CATION["Ca"], size="scriptsize")
    for j, y in enumerate((3.75, 5.15)):
        for i in range(5):
            water(do, 1.2 + 1.9 * i, y, 0.42, 90 if j else -90)
    symbols.label((5, 7.9), r"\mathrm{CaSO_4\cdot 2\,H_2O}", pos="center")
    symbols.arrow((3.0, 7.0), (3.0, 3.1), color=UP, width=2)
    symbols.arrow((7.0, 3.1), (7.0, 7.0), color=DOWN, width=2)
    symbols.text((2.7, 5.4), STRUT + "heat", pos="left", gap=0, size="footnotesize")
    symbols.text((7.3, 5.4), STRUT + "water", pos="right", gap=0, size="footnotesize")
    symbols.label((5, 2.2), r"\mathrm{CaSO_4\cdot \tfrac{1}{2}\,H_2O}", pos="center")
    symbols.label((5, 5.05), r"\mathrm{1\tfrac{1}{2}\,H_2O}", pos="center", size="footnotesize")


@figure("i1-06-check-order-of-carbonates", size=(NARROW, 2.5), kind="graph",
        alt="Four lines that fall nearly parallel over the temperature, with the numbers 1 to 4. They cross zero near 575, 1110, 1372 and 1565 K. No metal is named.")
def order(c):
    page(c, NARROW, 2.5)
    X, Y = frame(c, 1.5, 1.3, 11.7, 5.75, (250, 1800), (-110, 200), (400, 600, 800, 1000, 1200, 1400, 1600), (-100, 0, 100, 200), xname="temperature (K)",
                 yname=r"$\Delta G$ (kJ/mol)", yl=["-100", "0", "+100", "+200"])
    c.segment((X(250), Y(0)), (X(1800), Y(0)), width=1.1)
    for i, m in enumerate(METALS):
        h, s = HEAT[m]
        a, b = max(298, 1000 * (h - 195) / s), min(1800, 1000 * (h + 105) / s)
        c.segment((X(a), Y(energy(m, a))), (X(b), Y(energy(m, b))), width=2, color="accent")
        t = 1000 * (h + 55) / s
        c.circle((X(t), Y(-55)), 0.24, n=36, fill="white", width=0.9)
        c.label((X(t), Y(-55)), str((3, 1, 4, 2)[i]), pos="center", size="footnotesize")


assert all(a < b for a, b in itertools.pairwise(1000 * h / s for h, s in HEAT.values()))
assert round(sum(HEATS), 1) == -0.1
