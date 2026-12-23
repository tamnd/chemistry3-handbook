"""A2, Chapter 10, fig:crs-hsqc-explained. The computed HSQC map of butan-2-one beside its skeleton."""

from _a2_10 import CARBON, FULL, HSQC, PROTON, STRUT, Axis, Signal, carbon_side, comb, drawn, figure, frame, math, page, spots, tag


@figure("a2-10-hsqc-explained", size=(FULL, 3.2), aspect="auto", kind="spectrum",
        alt="The computed HSQC map of butan-2-one, with the proton signals b 2.45, c 2.14 and a 1.06 on top and the carbon lines A 209.3, B "
            "36.9, C 29.4 and D 7.9 at the left. Spots stand at b with B, c with C and a with D. A dashed line runs at A and has no "
            "spot. At the right the skeleton with the letters at its atoms; A is the C=O.")
def explained(c):
    page(c, FULL, 3.2)
    across, down = Axis([(2.8, 0.7, 1.2, 7.4)]), Axis([(0, 46, 6.7, 2.55), (203, 215, 2.35, 1.25)])
    frame(c, across, down, (2.5, 2, 1.5, 1), (10, 20, 30, 40, 210))
    carbons = {"A": 209.3, "B": 36.9, "C": 29.4, "D": 7.9}
    signals = [Signal(1.06, 3, ((7.3, 2),)), Signal(2.45, 2, ((7.3, 3),)), Signal(2.14, 3)]
    c.segment((1.2, down.at(209.3)), (7.4, down.at(209.3)), color=CARBON, width=1.0, dash="dashed")
    comb(c, across, 6.77, 0.85, signals, "abc")
    carbon_side(c, down, 1.12, carbons)
    for x, n, p in ((2.45, "B", "b"), (2.14, "C", "c"), (1.06, "D", "a")):
        spots(c, across, down, ((x, carbons[n]),), HSQC, 0.14)
        left = p == "a"
        c.text((across.at(x) + (-0.25 if left else 0.25), down.at(carbons[n]) - 0.02), STRUT + f"{p} on {n}", pos="left" if left else "right", gap=0)
    d = drawn(c, "butan-2-one", 10.7, 4.5, 1.2)
    for n, letters, angle in ((1, ("D", "a"), 250), (2, ("B", "b"), 90), (4, ("C", "c"), 20)):
        tag(c, d, n, letters[0], angle, 0.36)
        x, y = d.atom(n)
        c.text((x + 0.36 * math.cos(math.radians(angle)) + 0.3, y + 0.36 * math.sin(math.radians(angle))), STRUT + letters[1], color=PROTON)
    tag(c, d, 3, "A", 60, 0.34)
