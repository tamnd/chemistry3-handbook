"""I2, Chapter 4, fig:cfs-holds. The heat set free when five metal ions go into water, each with two chloride ions, and the part of it that comes from the gap."""

from _i2_04 import page, tint
from _i2_numbers import GAP, KJ, STABILIZATION, hydration
from chb.figlib import FULL, figure

COLOURS = "real"
ALL, PART = "#64748B", "#7C3AED"
METALS = ("Ca", "Mn", "Fe", "Ni", "Zn")
CHLORIDE = -233.13, -167.16                       # kJ/mol: heats of formation of Cl- as a gas and in water (wagman1982)


def heat(metal):
    """M2+ and two Cl- go from the gas into water: the charges add to zero, so no zero for the ion of hydrogen is needed."""
    return -hydration(metal) - 2 * (CHLORIDE[1] - CHLORIDE[0])


def from_the_gap(metal):
    """The energy of the d electrons below the mean, in kJ/mol; the energy for pairs is not in it."""
    return STABILIZATION[metal] * GAP[f"[{metal}(H2O)6]2+"][0] * KJ if STABILIZATION[metal] else 0.0


@figure("i2-04-what-holds-the-ligand", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Five long bars for the heat that is set free when the metal ion and two chloride ions go into water, in kilojoules per mole: "
            "calcium 2,337, manganese 2,608, iron 2,707, nickel 2,853, zinc 2,805. A small dark part at the end of a bar comes from the gap: 50 for iron, 122 for nickel and none for calcium, manganese and zinc.")
def what_holds_the_ligand(c):
    page(c, FULL, 2.5)
    x0, k = 1.9, 8.6 / 3000
    for i, metal in enumerate(METALS):
        y = 5.15 - 0.82 * i
        total, part = heat(metal), from_the_gap(metal)
        for a, b, hue, f in ((0, total - part, ALL, 0.62), (total - part, total, PART, 0.2)):
            if b > a:
                c.polygon([(x0 + k * a, y - 0.27), (x0 + k * b, y - 0.27), (x0 + k * b, y + 0.27), (x0 + k * a, y + 0.27)], fill=tint(hue, f), color=hue, width=0.9)
        c.label((x0 - 0.2, y), rf"\mathrm{{{metal}^{{2+}}}}", pos="left", gap=0)
        c.text((x0 + k * total + 0.15, y), f"{total:,.0f}", pos="right", gap=0)
        c.text((12.3, y), f"{part:.0f}", gap=0, color=PART)
    assert round(from_the_gap("Fe")) == 50 and round(from_the_gap("Ni")) == 122 and [round(heat(m)) for m in METALS] == [2337, 2608, 2707, 2853, 2805]
    c.text((12.3, 5.85), "from the gap", gap=0, color=PART)
    c.text((x0, 5.85), r"heat set free, in kJ/mol", pos="right", gap=0)
    for v in (0, 1000, 2000, 3000):
        c.segment((x0 + k * v, 1.35), (x0 + k * v, 1.22), width=1.0)
        c.text((x0 + k * v, 0.95), f"{v:,}", gap=0)
    c.segment((x0, 1.35), (x0 + k * 3000, 1.35), width=1.0)
    c.text((x0 + k * 1500, 0.4), r"one ion of the metal and two $\mathrm{Cl^-}$ go from the gas into water", gap=0, color="muted")
