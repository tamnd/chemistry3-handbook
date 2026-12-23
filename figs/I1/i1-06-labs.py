"""I1, Chapter 6, the labs: two cups and a scale, the simulated readings, and a dark plate with three drops."""

from _i1_06 import DOWN, FULL, MARK, PUSH, STRUT, WATER, card, cup, frame, math, page, tint, words

from chb.figlib import figure

TIMES = (0, 15, 30, 60, 90, 120)
LOST_A = (0, 0.36, 0.63, 0.92, 1.11, 1.25)                                            # g, simulated, the table of lab:ear-shell-on-a-scale
LOST_B = (0, 0.06, 0.13, 0.25, 0.38, 0.50)
REST = tuple(round(a - b, 2) for a, b in zip(LOST_A, LOST_B, strict=True))
MOST = 2.0 * 0.95 * 44.01 / 100.09
assert REST == (0, 0.30, 0.50, 0.67, 0.73, 0.75) and round(MOST, 3) == 0.835


@figure("i1-06-lab-egg-on-scale", size=(FULL, 2.5), kind="apparatus",
        alt="Left, cup A stands on a scale with vinegar, pieces of eggshell at the bottom and bubbles; a gas goes up out of the open cup. Right, cup B with the same vinegar and no shell. "
            "Arrows say that each cup goes on the scale in turn.")
def cups(c):
    page(c, FULL, 2.5)
    c.segment((0.2, 0.7), (13.4, 0.7), width=1.4)
    c.polygon([(1.3, 0.7), (6.1, 0.7), (5.8, 1.45), (1.6, 1.45)], fill="#DDE2E7", width=1.1)
    c.rounded_rect(2.7, 0.85, 4.7, 1.3, 0.08, fill="#CFE8D3", color="muted", width=0.8)
    c.label((3.7, 1.07), r"\text{0.00 g}", pos="center", size="scriptsize", tick=True)
    c.segment((1.4, 1.55), (6.0, 1.55), width=2.4)
    vinegar = "#F4EBC4"
    for x, y, name in ((2.5, 1.62, "A"), (9.6, 0.75, "B")):
        cup(c, x, y, 2.4, 2.9, 1.9, fill=vinegar, lean=0.22)
        c.text((x + 1.2, y + 1.45), STRUT + name, size="large")
    for i in range(7):
        x, y = 2.68 + 0.31 * i, 1.72 + 0.07 * (i % 2)
        c.polygon([(x - 0.13, y - 0.03), (x + 0.1, y - 0.06), (x + 0.16, y + 0.1), (x - 0.06, y + 0.13)], fill="#F6E3CF", width=0.8)
    for i, (x, y) in enumerate(((2.8, 2.2), (3.1, 2.65), (3.35, 2.15), (4.0, 2.3), (4.3, 2.75), (4.55, 2.2), (2.75, 3.05), (4.6, 3.2), (3.9, 3.35))):
        c.circle((x, y), 0.055 + 0.015 * (i % 3), n=20, fill="white", width=0.7)
    for x in (3.2, 3.7, 4.2):
        c.path([(x, 4.0), (x + 0.12, 4.35), (x - 0.08, 4.75), (x + 0.04, 5.2)], color="muted", width=1.6, arrow="->", smooth=True)
    c.label((4.5, 5.0), r"\mathrm{CO_2}\ \text{goes away}", pos="right", gap=0, size="footnotesize")
    c.text((10.8, 3.95), STRUT + "open, no shell", size="footnotesize")
    c.arrow((9.1, 1.9), (6.4, 1.9), both=True, width=1.8, color=MARK)
    words(c, 7.75, 2.75, ("in turn", "on the scale"), pos="center", color=MARK)
    c.text((3.7, 0.3), STRUT + "vinegar with 2.0 g of eggshell", size="footnotesize")
    c.text((10.8, 0.3), STRUT + "the same vinegar", size="footnotesize")
    c.text((3.7, 5.85), STRUT + "never a lid", size="footnotesize", color=PUSH)


@figure("i1-06-data-mass-of-gas", size=(FULL, 2.9), kind="graph",
        alt="A graph of the mass lost over two hours, simulated. Cup A loses 1.25 g, fast at first. Cup B loses 0.50 g in a straight line. The difference rises to 0.75 g and becomes flat, "
            "under a dashed line at 0.835 g.")
def gas(c):
    page(c, FULL, 2.9)
    X, Y = frame(c, 1.2, 1.35, 10.2, 6.7, (0, 124), (0, 1.38), (0, 30, 60, 90, 120), (0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2), xname="time (min)", yname="mass lost (g), simulated",
                 yl=["0", "0.2", "0.4", "0.6", "0.8", "1.0", "1.2"])
    c.segment((X(0), Y(MOST)), (X(124), Y(MOST)), color=MARK, width=1.2, dash="dashed")
    for data, colour, w in ((LOST_A, "#8A5A2B", 1.6), (LOST_B, DOWN, 1.6), (REST, MARK, 2.4)):
        c.path([(X(t), Y(v)) for t, v in zip(TIMES, data, strict=True)], color=colour, width=w)
        for t, v in zip(TIMES, data, strict=True):
            c.circle((X(t), Y(v)), 0.1, n=24, fill="white" if data is not REST else MARK, color=colour, width=1.3)
    for v, name, colour in ((1.25, "cup A, with shell", "#8A5A2B"), (MOST + 0.02, "the most: 0.835 g", MARK), (0.735, "difference: 0.75 g", MARK), (0.5, "cup B, no shell", DOWN)):
        c.text((10.35, Y(v)), STRUT + name, pos="right", gap=0, size="footnotesize", color=colour)


@figure("i1-06-lab-white-rings", size=(FULL, 2.3), kind="drawing",
        alt="Two dark plates. In the evening three wet places, with the labels tap, mineral and distilled. In the morning the mineral place has a thick white ring, the tap place a thin ring, "
            "and the distilled place shows next to nothing.")
def rings(c):
    page(c, FULL, 2.3)
    names = ("tap", "mineral", "distilled")
    for x, head in ((3.35, "in the evening"), (10.2, "in the morning")):
        c.path([(x + 3.2 * math.cos(0.1 * i), 2.75 + 2.1 * math.sin(0.1 * i)) for i in range(63)], closed=True, fill="#33404D", width=1.1)
        c.path([(x + 2.75 * math.cos(0.1 * i), 2.78 + 1.72 * math.sin(0.1 * i)) for i in range(63)], closed=True, color="#5C6B7A", width=0.9)
        c.text((x, 5.35), STRUT + head)
        for i, w in enumerate(names):
            u = x + 1.7 * (i - 1)
            shape = lambda r, u=u: [(u + r * math.cos(0.1 * j), 2.95 + 0.72 * r * math.sin(0.1 * j)) for j in range(63)]
            if x < 6:
                c.path(shape(0.66), closed=True, fill=tint(WATER, 0.1), color="#EAF4FC", width=1.0, opacity=0.75)
                c.path([(u - 0.35, 3.13), (u - 0.15, 3.24), (u + 0.1, 3.25)], color="white", width=1.8)
            elif i < 2:
                c.path(shape(0.62), closed=True, color="#FFFFFF" if i else "#C9D2DB", width=5.0 if i else 1.6)
                c.path(shape(0.38), closed=True, color="#AEB9C4" if i else "#7C8997", width=1.6 if i else 0.7)
            card(c, u - 0.72, 1.55, u + 0.72, 2.05, r=0.06, fill="white")
            c.text((u, 1.8), STRUT + w, size="footnotesize")
    c.arrow((6.55, 0.42), (7.05, 0.42), width=1.8, color="muted")
    c.text((6.3, 0.4), STRUT + "ten drops of each water", pos="left", gap=0, size="footnotesize")
    c.text((7.3, 0.4), STRUT + "what the water left behind", pos="right", gap=0, size="footnotesize")
