"""B2, Chapter 6: from pyruvate to ethanol, the carbon atoms that become gas, and a table with three holes."""

from itertools import pairwise

from _b2_06 import (
    ALCOHOL,
    CH3,
    CO2,
    COO,
    ELECTRON,
    FULL,
    GAS,
    GREY,
    HEAT,
    INK,
    OXYGEN,
    PROTON,
    SUGAR,
    WRONG,
    bent,
    bond,
    card,
    cross,
    figure,
    from_tray,
    group,
    page,
    pair,
    rect,
    tint,
    words,
)

HELPER = "#6D28D9"


def helper(c, x, y, taken=False):
    """The helper of the enzyme: a box with the carbon atom that binds, and nitrogen. taken is the state with the pair on the nitrogen."""
    c.rounded_rect(x - 0.38, y - 0.62, x + 1.65, y + 0.62, 0.14, fill=tint(HELPER, 0.92), color=HELPER, width=1.2)
    group(c, x, y, "C", HELPER, fill=tint(HELPER, 0.92))
    group(c, x + 1.1, y, "N" if taken else r"$\mathrm{N^+}$", HELPER, r=0.24 if taken else 0.33, fill=tint(HELPER, 0.92))
    bond(c, (x, y), (x + 1.1, y), 1 if taken else 2, HELPER, b=0.24 if taken else 0.3)
    if taken:
        pair(c, x + 1.1, y + 0.33, 90)


@figure("b2-06-carbon-dioxide-leaves", size=(FULL, 3.45), kind="mechanism",
        alt="Above, pyruvate without a helper: the bond to the charged end opens, the pair stays on the carbon of the C=O, and a red cross says that this does not go. "
            "Below, three stages with the helper: pyruvate bound to a carbon that has a double bond to a positive nitrogen; carbon dioxide leaves and the pair goes to the nitrogen; "
            "the pair comes back, takes a proton, and ethanal and the helper are free.")
def gas_leaves(c):
    page(c, FULL, 3.45)
    y = 7.0
    words(c, 0.1, 8.35, "without a helper", GREY, "right")
    group(c, 1.2, y, CH3, r=0.36)
    group(c, 2.5, y, "C")
    group(c, 2.5, y + 1.15, "O", OXYGEN)
    group(c, 3.9, y, COO, r=0.44)
    bond(c, (1.2, y), (2.5, y), a=0.36)
    bond(c, (2.5, y), (2.5, y + 1.15), 2)
    bond(c, (2.5, y), (3.9, y), b=0.44)
    bent(c, (3.1, y - 0.12), (2.6, y - 0.28), -0.25)
    c.arrow((4.9, y), (6.1, y), color=GREY, width=1.4, dash="dashed")
    cross(c, 5.45, y, 0.24)
    group(c, 6.9, y, CH3, r=0.36)
    group(c, 8.2, y, "C")
    group(c, 8.2, y + 1.15, "O", OXYGEN)
    bond(c, (6.9, y), (8.2, y), a=0.36)
    bond(c, (8.2, y), (8.2, y + 1.15), 2)
    pair(c, 8.55, y, 0)
    words(c, 8.85, y + 0.18, "$-$", HEAT)
    words(c, 9.4, y + 0.2, "the pair sits on one atom", WRONG, "right", size="footnotesize")
    words(c, 9.4, y - 0.3, "and nobody shares it", WRONG, "right", size="footnotesize")
    c.segment((0.1, 5.75), (13.3, 5.75), color=tint(GREY, 0.6), width=0.7)
    words(c, 0.1, 5.35, "with the helper", HELPER, "right")
    y = 2.9
    group(c, 0.55, y, CH3, r=0.36)
    group(c, 1.75, y, "C")
    group(c, 1.75, y + 1.1, "OH", OXYGEN, r=0.32)
    group(c, 1.75, y - 1.25, COO, r=0.36)
    helper(c, 3.0, y)
    for q, b in (((0.55, y), 0.36), ((1.75, y + 1.1), 0.3), ((1.75, y - 1.25), 0.3), ((3.0, y), 0.24)):
        bond(c, (1.75, y), q, b=b)
    bent(c, (1.88, y - 0.6), (2.38, y - 0.1), -0.22)
    bent(c, (3.55, y + 0.12), (4.0, y + 0.36), 0.22)
    c.arrow((4.85, y), (5.55, y), color=INK, width=1.5)
    group(c, 6.0, y, CH3, r=0.36)
    group(c, 7.05, y, "C")
    group(c, 7.05, y + 1.1, "OH", OXYGEN, r=0.32)
    helper(c, 8.15, y, True)
    bond(c, (6.0, y), (7.05, y), a=0.36)
    bond(c, (7.05, y), (7.05, y + 1.1), b=0.3)
    bond(c, (7.05, y), (8.15, y), 2)
    c.arrow((6.6, y - 0.65), (6.6, y - 1.45), color=GAS, width=1.5)
    words(c, 6.6, y - 1.8, CO2 + " leaves", GAS)
    c.arrow((10.0, y), (10.7, y), color=INK, width=1.5)
    group(c, 10.35, y + 0.55, r"$\mathrm{H^+}$", PROTON, r=0.3)
    group(c, 11.2, y, CH3, r=0.36)
    group(c, 12.25, y, "C")
    group(c, 12.25, y + 1.1, "O", OXYGEN)
    group(c, 13.05, y - 0.6, "H", PROTON)
    bond(c, (11.2, y), (12.25, y), a=0.36)
    bond(c, (12.25, y), (12.25, y + 1.1), 2)
    bond(c, (12.25, y), (13.05, y - 0.6))
    words(c, 12.1, y - 1.25, "ethanal", INK)
    words(c, 12.1, y - 1.8, "the helper is free", HELPER, size="footnotesize")
    words(c, 1.9, 0.5, "pyruvate on the helper", GREY)
    words(c, 8.2, 0.5, "the pair waits on N", GREY)


@figure("b2-06-hydride-to-aldehyde", size=(FULL, 2.25), kind="mechanism",
        alt="On the left a full tray, NADH, with a hydrogen atom. A curved arrow leads from the bond of this hydrogen to the carbon of ethanal, a second one from the double bond to the oxygen, "
            "and a third one from the oxygen to a proton. On the right the empty tray and ethanol, which has the hydrogen on its carbon.")
def hydride(c):
    page(c, FULL, 2.25)
    from_tray(c, "H", "ethanol", "ethanal", "from the water")


@figure("b2-06-which-carbon-is-gas", size=(FULL, 2.9), kind="structure",
        alt="Glucose as a chain of six numbered carbon atoms. It is cut between 3 and 4. Each half is a pyruvate with the charged end at atom 3 or atom 4. "
            "These two atoms become carbon dioxide. Atoms 1 and 2, and atoms 6 and 5, stay together in two ethanol.")
def carbons(c):
    page(c, FULL, 2.9)
    gone = (3, 4)

    def disc(x, y, n):
        ink = GAS if n in gone else ALCOHOL
        c.circle((x, y), 0.3, fill=tint(ink, 0.35) if n in gone else tint(ink, 0.75), color=ink, width=1.3)
        words(c, x, y, str(n))

    xs = [3.2 + 1.5 * k for k in range(6)]
    for a, b in pairwise(xs):
        c.segment((a + 0.3, 6.5), (b - 0.3, 6.5), color=INK, width=1.2)
    for k, x in enumerate(xs):
        disc(x, 6.5, k + 1)
    c.segment((6.95, 5.95), (6.95, 7.05), color=HEAT, width=1.6, dash="dashed")
    words(c, 0.2, 6.5, "glucose", SUGAR, "right")
    words(c, 0.2, 3.95, "2 pyruvate", INK, "right")
    words(c, 0.2, 1.1, "at the end", INK, "right")
    for side, order in ((-1, (1, 2, 3)), (1, (6, 5, 4))):
        us = [6.95 + side * (4.2 - 1.35 * k) for k in range(3)]
        for a, b in pairwise(us):
            c.segment((min(a, b) + 0.3, 3.95), (max(a, b) - 0.3, 3.95), color=INK, width=1.2)
        for u, n, said in zip(us, order, (CH3, "C=O", COO), strict=True):
            disc(u, 3.95, n)
            words(c, u, 4.55, said, GREY, size="footnotesize")
        c.arrow((6.95 + side * 2.4, 5.95), (6.95 + side * 2.8, 5.0), color=INK, width=1.3)
        disc(us[0], 1.1, order[0])
        disc(us[1], 1.1, order[1])
        c.segment((min(us[:2]) + 0.3, 1.1), (max(us[:2]) - 0.3, 1.1), color=INK, width=1.2)
        words(c, sum(us[:2]) / 2, 0.4, "ethanol", ALCOHOL)
        disc(us[2], 1.1, order[2])
        for x in us[:2]:
            c.arrow((x, 3.5), (x, 1.6), color=ALCOHOL, width=1.1)
        c.arrow((us[2], 3.5), (us[2], 1.6), color=GAS, width=1.6)
    words(c, 6.95, 0.4, "2 " + CO2, GAS)


@figure("b2-06-check-alcohol-books", size=(FULL, 2.3), kind="drawing",
        alt="A table with the columns carbon, electrons and ATP. One glucose: 6 and 24. Out: one glycerol with 3 and 14; one ethanal with 2 and an empty field; one carbon dioxide with an empty field and 0. "
            "The field for the ATP in all is empty too.")
def holes(c):
    page(c, FULL, 2.3)
    card(c, 0.3, 0.2, 13.1, 5.6)
    for x, said in ((6.4, "carbon"), (8.9, "electrons"), (11.6, "ATP in all")):
        words(c, x, 5.15, said, GREY)
    c.segment((0.5, 4.75), (12.9, 4.75), color=GREY, width=0.8)
    rows = (("in: 1 glucose", "6", "24"), ("out: 1 glycerol", "3", "14"), ("out: 1 ethanal", "2", None), ("out: 1 " + CO2, None, "0"))
    for k, (said, *numbers) in enumerate(rows):
        y = 4.2 - 1.05 * k
        words(c, 0.8, y, said, SUGAR if k == 0 else INK, "right")
        for x, n in zip((6.4, 8.9), numbers, strict=True):
            if n is None:
                rect(c, x - 0.55, y - 0.36, x + 0.55, y + 0.36, "white", ELECTRON if x > 7 else INK, 1.2)
                words(c, x, y, "?")
            else:
                words(c, x, y, n)
    rect(c, 11.05, 2.25, 12.15, 2.97, "white", INK, 1.2)
    words(c, 11.6, 2.61, "?")
