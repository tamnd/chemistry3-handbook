"""A1, Chapter 9, fig:grv-residue-account. Two invented waters: the sum of the label and what stays when the water dries."""

from _a1_09 import ANALYTE, PRODUCT, STRUT, TITRANT, W, lines, page, tint

from chb.figlib import FULL, figure

H = 2.85
M = {"HCO3": 61.017, "CO3": 60.008, "Ca": 40.078, "SO4": 96.056, "W": 18.015}
ONE = {"Ca": 85, "Mg": 24, "Na": 6, "Cl": 8, "SO4": 14, "HCO3": 360}
TWO = {"Ca": 480, "Mg": 60, "Na": 10, "Cl": 8, "SO4": 1160, "HCO3": 300}


def account(w, gypsum):
    """Sum of the label, mass that leaves as carbon dioxide and water, mass of water that gypsum takes."""
    gone = w["HCO3"] - w["HCO3"] / M["HCO3"] / 2 * M["CO3"]
    comes = min(w["Ca"] / M["Ca"] - w["HCO3"] / M["HCO3"] / 2, w["SO4"] / M["SO4"]) * 2 * M["W"] if gypsum else 0
    return sum(w.values()), gone, comes


A, B = account(ONE, False), account(TWO, True)
assert (A[0], round(A[0] - A[1])) == (497, 314)
assert (B[0], round(B[0] - B[1] + B[2], -1)) == (2018, 2210)


@figure("a1-09-lab-residue-account", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two pairs of bars. Left water: the sum of the label is 497 milligrams a litre, and 314 stay, because carbon dioxide and water leave. Right water: the sum is 2,018, some gas leaves, but water in the crystals of gypsum "
            "comes in, and the ring weighs 2,210.")
def bars(c):
    page(c, FULL, H)
    base, s = 1.45, W / 2
    c.segment((s, 0.3), (s, 7.0), color="light", width=0.8)
    for i, ((total, gone, comes), full) in enumerate(((A, 560), (B, 2500))):
        k, x1, x2, x0 = 4.7 / full, i * s + 1.7, i * s + 4.2, i * s
        stays = total - gone
        c.polygon([(x1 - 0.6, base), (x1 + 0.6, base), (x1 + 0.6, base + k * total), (x1 - 0.6, base + k * total)], fill=tint(ANALYTE, 0.6), color=ANALYTE, width=1.0)
        c.polygon([(x2 - 0.6, base), (x2 + 0.6, base), (x2 + 0.6, base + k * stays), (x2 - 0.6, base + k * stays)], fill=tint(PRODUCT, 0.6), color=PRODUCT, width=1.0)
        c.polygon([(x2 - 0.6, base + k * stays), (x2 + 0.6, base + k * stays), (x2 + 0.6, base + k * total), (x2 - 0.6, base + k * total)], color=TITRANT, width=1.0, dash="dashed")
        if comes:
            c.polygon([(x2 - 0.6, base + k * stays), (x2 + 0.6, base + k * stays), (x2 + 0.6, base + k * (stays + comes)), (x2 - 0.6, base + k * (stays + comes))], fill="#BFDBFE", color=ANALYTE, width=1.0)
        c.segment((x0 + 0.7, base), (x0 + 5.2, base), color="muted", width=1.1)
        end = round(stays) if not comes else round(stays + comes, -1)
        c.text((x1, base + k * total + 0.3), STRUT + (f"{total:,}" if total < 10000 else "") + " mg")
        c.text((x2, base + k * max(total if not comes else 0, stays + comes) + 0.3 if comes else base + k * stays / 2), STRUT + f"{end:,.0f} mg")
        lines(c, x1, 0.8, ("sum of", "the label"), color="mutedtext")
        lines(c, x2, 0.8, ("what", "stays"), color="mutedtext")
    c.text((s / 2, 6.75), STRUT + "\\textbf{much hydrogencarbonate}")
    c.text((1.5 * s, 6.75), STRUT + "\\textbf{much calcium and sulfate}")
    k = 4.7 / 560
    lines(c, 4.95, base + k * (A[0] - A[1] / 2), ("a gas and", "water leave"), pos="right", color=TITRANT)
    k = 4.7 / 2500
    lines(c, s + 4.95, base + k * (B[0] - B[1] + B[2] / 2), ("water in", "crystals"), pos="right", color=ANALYTE)
