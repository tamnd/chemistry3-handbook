"""O1, Chapter 7, fig:hil-radical-and-anion-ladders. What a neighbour saves for a radical and for a cation, on one scale, and four carbanions by pKa."""

from _o1_07 import GREY, HIGH, HILL, LOW, page

from chb.figlib import FULL, figure, levels

RADICAL = {"methyl": 439, "primary": 423, "secondary": 413, "tertiary": 404, "benzyl": 376, "allyl": 372}
CATION = {"methyl": 1388, "primary": 1206, "allyl": 1156, "secondary": 1124, "benzyl": 1075, "tertiary": 1050}
ANION = (("methane, sp³", 60), ("ethene, sp²", 44), ("ethyne, sp", 25), ("beside C=O", 19.3))
assert RADICAL["methyl"] - RADICAL["tertiary"] == 35 and CATION["methyl"] - CATION["tertiary"] == 338


@figure("o1-07-radical-and-anion-ladders", size=(FULL, 3.3), kind="graph",
        alt="Left: two columns on one scale of kilojoule per mole below methyl. The radicals lie close together, from 0 to 67 below. The cations spread from 0 to 338 below. "
            "Right: four carbanions by the pKa of their C H bond: methane 60, ethene 44, ethyne 25, and beside a C O group 19.3.")
def ladders(c):
    page(c, FULL, 3.3)
    top = 7.0

    def y(d):
        return top - 0.0185 * d

    for d in range(0, 351, 50):
        for a, b in ((1.0, 2.3), (4.7, 5.7)):
            c.segment((a, y(d)), (b, y(d)), color="light", width=0.4)
        c.label((1.0, y(d)), "0" if d == 0 else f"-{d}", pos="left", gap=3, size="footnotesize", tick=True)
    c.segment((1.0, y(350)), (1.0, y(0)), color="ink", width=0.6)
    for rows, x, ink, words in ((RADICAL, 1.3, HILL, "radicals"), (CATION, 4.7, GREY, "cations")):
        gaps = [rows["methyl"] - v for v in rows.values()]
        high = levels.spread([y(d) for d in gaps], 0.42)
        for name, d, h in zip(rows, gaps, high, strict=True):
            c.segment((x, y(d)), (x + 1.0, y(d)), color=ink, width=1.8)
            c.segment((x + 1.05, y(d)), (x + 1.3, h), color="muted", width=0.5)
            c.text((x + 1.35, h), name, pos="right", gap=0, color=ink)
        c.text((x + 0.2, 7.75), words, pos="right", gap=0, color=ink)
    c.text((4.3, 0.2), "saved against methyl (kJ/mol)", pos="center")

    def z(p):
        return 0.8 + 0.124 * (p - 10)

    for p in range(10, 61, 10):
        c.segment((9.3, z(p)), (10.5, z(p)), color="light", width=0.4)
        c.label((9.3, z(p)), str(p), pos="left", gap=3, size="footnotesize", tick=True)
    c.segment((9.3, z(10)), (9.3, z(60)), color="ink", width=0.6)
    for (name, p), ink in zip(ANION, (LOW, LOW, LOW, HIGH), strict=True):
        c.segment((9.6, z(p)), (10.5, z(p)), color=ink, width=1.8)
        c.text((10.65, z(p)), name, pos="right", gap=0, color=ink)
    c.text((9.6, 7.75), "carbanions", pos="right", gap=0, color=LOW)
    c.label((11.3, 0.2), r"\mathrm{p}K_\mathrm{a}\ \text{of the}\ \mathrm{C{-}H}\ \text{bond}", pos="center")
