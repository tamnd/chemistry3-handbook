"""I1, Chapter 6, Section 1: the price of three electrons, four ladders into water, and a notebook with wrong formulas."""

from _i1_06 import CATION, DOWN, FULL, GOLD, MARK, NARROW, PUSH, STRUT, UP, card, page, step, tint, words

from chb.figlib import figure

COST = {"Mg": (737.7, 1450.7, 7732.7), "Ca": (589.8, 1145.4, 4912.4)}                 # kJ/mol at 0 K, kramida2024
TOP = {"Mg": 2348.5, "Ca": 1925.9, "Sr": 1790.5, "Ba": 1660.4}                         # free ions over the metal, 25 °C, wagman1982
FOOT = {"Mg": -466.9, "Ca": -542.8, "Sr": -545.8, "Ba": -537.6}                       # ions in water
WAY = {"Mg": 2815.4, "Ca": 2468.7, "Sr": 2336.3, "Ba": 2198.0}
assert all(round(TOP[m] - FOOT[m], 1) == WAY[m] for m in TOP)


@figure("i1-06-third-electron-wall", size=(FULL, 2.7), kind="graph",
        alt="Bars for the price of three electrons. Magnesium: 738, 1451 and 7733 kJ/mol. Calcium: 590, 1145 and 4912 kJ/mol. The third bar of each metal is several times "
            "as high as the second, and it has another colour, because this electron comes from a full shell.")
def wall(c):
    page(c, FULL, 2.7)
    y0, k = 0.95, 4.9 / 7732.7
    for x, s, name in ((0.6, "Mg", "magnesium"), (7.3, "Ca", "calcium")):
        c.segment((x - 0.2, y0), (x + 5.4, y0), width=1.0)
        for i, v in enumerate(COST[s]):
            u = x + 1.75 * i
            c.polygon([(u, y0), (u + 1.3, y0), (u + 1.3, y0 + k * v), (u, y0 + k * v)], fill=tint(PUSH, 0.35) if i == 2 else GOLD, width=0.8)
            c.label((u + 0.65, y0 + k * v), f"{v:.0f}", pos="above", gap=3)
            c.text((u + 0.65, 0.65), STRUT + ("first", "second", "third")[i], size="footnotesize")
        c.text((x + 2.4, 0.2), STRUT + name)
        words(c, x + 0.1, 4.5, ("from the outer shell,", "with two electrons"), color="muted")
    c.text((0.4, 6.5), STRUT + "price of one electron (kJ/mol)", pos="right", gap=0, size="footnotesize")
    words(c, 12.75, 5.25, ("from a", "full shell"), pos="left", color=PUSH)


@figure("i1-06-why-two-pays", size=(FULL, 3.2), kind="energy-profile",
        alt="Four ladders to one scale, for magnesium, calcium, strontium and barium. From the line of the metal the way up to the free ions is 2348.5, 1925.9, 1790.5 and 1660.4 "
            "kJ/mol. The way down into water is 2815.4, 2468.7, 2336.3 and 2198.0. The feet lie 466.9, 542.8, 545.8 and 537.6 under the metal, the last three nearly at one height.")
def ladders(c):
    page(c, FULL, 3.2)
    k, y0 = 0.00204, 2.05
    c.segment((1.75, y0), (13.3, y0), width=1.2)
    words(c, 0.05, y0 + 0.62, ("the metal", "and water"))
    words(c, 0.05, y0 + 4.55, ("free ions", r"$\mathrm{M^{2+}(g)}$"))
    words(c, 0.05, y0 - 0.72, ("ions in", "water"))
    for i, s in enumerate(TOP):
        x = 2.15 + 2.85 * i
        top, foot = y0 + k * TOP[s], y0 + k * FOOT[s]
        step(c, x + 0.35, y0, top, f"+{TOP[s]:.1f}", pos="right", at=0.3, width=2.3)
        c.segment((x, top), (x + 1.95, top), width=1.7)
        step(c, x + 1.6, top, foot, "", width=2.3)
        c.label((x + 1.6, y0 + 0.62 * (top - y0)), f"-{WAY[s]:.1f}", pos="left", gap=4, color=DOWN, size="footnotesize")
        c.segment((x + 0.9, foot), (x + 2.15, foot), width=2.6, color=CATION[s])
        c.label((x + 1.55, foot), f"-{-FOOT[s]:.1f}", pos="below", gap=4, size="footnotesize")
        c.label((x + 0.95, top), rf"\mathrm{{{s}^{{2+}}}}", pos="above", gap=3)
    c.text((13.3, 0.18), STRUT + "in kJ/mol", pos="left", gap=0, size="footnotesize", color="muted")
    c.text((0.05, 0.18), STRUT + "the three heavy metals end at nearly one height", pos="right", gap=0, size="footnotesize", color=MARK)


@figure("i1-06-check-charge", size=(NARROW, 1.75), kind="drawing",
        alt="A page of a notebook with six formulas: 1 MgCl2, 2 CaF, 3 SrSO4, 4 Ba2O, 5 Ca3(PO4)2 and 6 Mg(CO3)2.")
def check(c):
    w, h = 2.54 * NARROW, 2.54 * 1.75
    page(c, NARROW, 1.75)
    c.polygon([(0.1, 0.1), (w - 0.1, 0.1), (w - 0.1, h - 0.1), (0.1, h - 0.1)], fill="#FFFDF4", color="muted", width=0.9)
    for y in (0.75, 1.55, 2.35, 3.15, 3.95):
        c.segment((0.15, y), (w - 0.15, y), color=tint(UP, 0.7), width=0.6)
    c.segment((1.0, 0.1), (1.0, h - 0.1), color=tint(PUSH, 0.4), width=0.9)
    for i, f in enumerate((r"MgCl_2", "CaF", r"SrSO_4", r"Ba_2O", r"Ca_3(PO_4)_2", r"Mg(CO_3)_2")):
        x, y = 1.5 + 3.65 * (i % 3), 2.8 - 1.6 * (i // 3)
        card(c, x, y - 0.27, x + 0.52, y + 0.27, r=0.1)
        c.label((x + 0.26, y), str(i + 1), pos="center", size="footnotesize", tick=True)
        c.label((x + 0.75, y), rf"\mathrm{{{f}}}", pos="right", gap=0, size="large")
