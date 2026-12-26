"""B2, Chapter 8, Section 4: the crowded circle, the three ketone bodies, the liver and the brain, the ratio that shows a tray, and the check."""

from _b2_08 import (ACCENT, COA, ELECTRON, FAT, FULL, GREY, RIGHT, SMALL, SUGAR, WRONG, cross, figure, mol, page, pair, panel, road, say, tint, tray)
from _b2_ideas import box, link
from _b2_plot import Plot


def helper(c, x, y, r=0.17):
    """An oxaloacetate in a count: four carbon atoms in a square."""
    for a in (-1, 1):
        for b in (-1, 1):
            c.circle((x + 0.8 * a * r, y + 0.8 * b * r), 0.62 * r, fill=SUGAR, color=SUGAR, width=0.8)


@figure("b2-08-crowded-circle", size=(FULL, 2.7), kind="mechanism",
        alt="In the middle a circle of arrows with two helpers left. From the left many acetyl groups come in from fat, more than the helpers can take. To the right helpers leave the circle to make glucose. Below, two acetyl groups without a helper join to a molecule of four carbon atoms.")
def crowded(c):
    page(c, FULL, 2.7)
    X, Y, R = 7.0, 4.35, 1.25
    for k in range(4):
        road(c, X, Y, R, 128 - 90 * k, 52 - 90 * k, RIGHT, 2.0)
    for x in (-0.35, 0.35):
        helper(c, X + x, Y + 0.25)
    say(c, X, Y - 0.3, "two helpers", size=SMALL)
    say(c, 0.4, 6.35, "from fat: many acetyl groups", "right", ACCENT, SMALL)
    for x, y in ((0.7, 5.6), (1.7, 5.3), (2.8, 5.65), (3.8, 5.3), (0.9, 4.6), (2.0, 4.35), (3.1, 4.6), (1.3, 3.65), (2.5, 3.5)):
        pair(c, x, y, 0.17)
    c.arrow((4.2, 4.7), (5.45, 4.5), color=ACCENT, width=2.0)
    c.arrow((8.5, 4.5), (10.0, 4.9), color=SUGAR, width=2.0)
    for x, y in ((10.5, 5.1), (11.3, 5.35), (10.95, 4.55)):
        helper(c, x, y)
    say(c, 9.6, 6.35, "helpers leave", "right", SUGAR, SMALL)
    say(c, 9.75, 3.75, "to make glucose", "right", SUGAR, SMALL)
    c.arrow((2.6, 3.1), (4.4, 1.55), color=WRONG, width=2.0)
    for x in (4.9, 5.85):
        pair(c, x, 1.25, 0.17)
    c.segment((5.23, 1.25), (5.52, 1.25), color=WRONG, width=2.0)
    say(c, 6.35, 1.25, "no helper free: two of them join", "right", WRONG, SMALL)
    say(c, 5.38, 0.65, "4 carbon atoms", size=SMALL, color="mutedtext")


@figure("b2-08-three-small-travellers", size=(FULL, 2.5), kind="structure",
        alt="On the left acetoacetate: a CH3, a C=O, a CH2 and a carboxylate. An arrow with NADH leads up to 3-hydroxybutyrate, where an OH stands in the place of the C=O. An arrow with carbon dioxide leaving leads down to acetone, a C=O between two CH3 groups.")
def three(c):
    page(c, FULL, 2.5)
    mol(c, "3-oxobutanoate", 2.6, 3.4, bond=0.85)
    say(c, 2.6, 1.9, "acetoacetate")
    mol(c, "3-hydroxybutanoate", 10.6, 5.0, bond=0.8)
    say(c, 10.6, 3.65, "3-hydroxybutyrate")
    mol(c, "acetone", 10.6, 1.65, bond=0.8)
    say(c, 10.6, 0.55, "acetone")
    c.arrow((5.0, 3.9), (8.0, 5.0), color=ELECTRON, width=1.6)
    c.arrow((5.0, 2.9), (8.6, 1.6), color=RIGHT, width=1.6)
    tray(c, 4.6, 5.55, True, False, 0.26, "")
    say(c, 5.05, 5.75, "NADH gives", size=SMALL, pos="right")
    say(c, 5.05, 5.33, "two electrons", size=SMALL, pos="right")
    say(c, 6.9, 1.6, r"$\mathrm{CO_2}$ goes", "left", size=SMALL)


@figure("b2-08-liver-makes-brain-uses", size=(FULL, 2.6), kind="map",
        alt="Two panels with the blood between them. In the liver: fatty acids become acetyl groups, and these become ketone bodies. An arrow leads through the blood to the brain. There ketone bodies become acetyl groups again, and these go into the citric acid cycle. In the liver the way back from ketone bodies to acetyl groups has a cross.")
def organs(c):
    page(c, FULL, 2.6)
    for x0, x1, t in ((0.15, 5.3, "the liver"), (8.15, 13.3, "the brain")):
        panel(c, x0, 0.2, x1, 6.4, t)
    c.polygon([(5.4, 0.7), (8.05, 0.7), (8.05, 2.1), (5.4, 2.1)], fill=tint(WRONG, 0.9), color=None)
    say(c, 6.72, 2.4, "the blood", color="mutedtext", size=SMALL)
    a = box(c, 2.7, 5.1, 3.0, 0.75, "fatty acids", FAT)
    b = box(c, 2.7, 3.3, 3.0, 0.75, "acetyl groups", ACCENT)
    d = box(c, 2.7, 1.4, 3.0, 0.75, "ketone bodies", WRONG, True)
    e = box(c, 10.75, 1.4, 3.0, 0.75, "ketone bodies", WRONG, True)
    f = box(c, 10.75, 3.3, 3.0, 0.75, "acetyl groups", ACCENT)
    g = box(c, 10.75, 5.1, 3.0, 0.75, "citric acid cycle", RIGHT)
    for u, v in ((a, b), (b, d), (d, e), (e, f), (f, g)):
        link(c, u, v)
    c.path([(4.35, 1.6), (4.75, 2.35), (4.35, 3.1)], color=GREY, width=1.3, dash="dashed", arrow="->")
    cross(c, 4.75, 2.35, 0.2)


@figure("b2-08-ratio-shows-the-tray", size=(FULL, 2.6), kind="graph",
        alt="The ratio of 3-hydroxybutyrate to acetoacetate against the ratio of NADH to NAD plus, both relative to a starting state of 1. A straight line from zero, computed. Crosses at 1 and 1, 2 and 2, 3 and 3.")
def ratio(c):
    page(c, FULL, 2.6)
    p = Plot(c, (1.6, 1.25, 7.6, 5.75), (0, 4), (0, 4))
    p.axes(range(5), range(5), "NADH to NAD⁺ in the liver, relative", "ratio of the two acids, relative", grid=True)
    p.points((0, 4), (0, 4), ELECTRON, 1.4)
    for k in (1, 2, 3):
        a, b = p.at(k, k)
        for s in (-1, 1):
            c.segment((a - 0.12, b - 0.12 * s), (a + 0.12, b + 0.12 * s), color=ELECTRON, width=1.6)
    say(c, *p.at(1.15, 0.8), "the start", "right", size=SMALL)
    # what the two states look like
    for k, (t, full) in enumerate((("the start: 1", 2), ("ratio twice as large: 2", 3))):
        y = 4.75 - 2.35 * k
        say(c, 8.5, y + 0.55, t, "right", "mutedtext", SMALL)
        for j in range(6):
            tray(c, 8.75 + 0.62 * j, y - 0.1, j < full, False, 0.24, "")
        say(c, 8.5, y - 0.75, ("2 full, 4 empty", "3 full, 3 empty")[k], "right", size=SMALL)
    say(c, 7.6, 6.1, "computed", "left", "mutedtext", SMALL)


@figure("b2-08-check-travellers", size=(FULL, 2.3), kind="map",
        alt="A scheme with four arrows. A: in the liver, acetyl coenzyme A becomes acetoacetate. B: in the liver, acetoacetate becomes 3-hydroxybutyrate. C: in the brain, acetoacetate becomes acetyl coenzyme A. D: in the liver, acetoacetate becomes acetyl coenzyme A.")
def check(c):
    page(c, FULL, 2.3)
    panel(c, 0.15, 0.2, 8.0, 5.65, "the liver")
    panel(c, 8.3, 0.2, 13.3, 5.65, "the brain")
    a = box(c, 2.2, 4.2, 2.9, 0.75, "acetyl-" + COA, ACCENT)
    b = box(c, 2.2, 1.35, 2.9, 0.75, "acetoacetate", WRONG)
    d = box(c, 6.2, 1.35, 3.1, 0.75, "3-hydroxybutyrate", WRONG)
    e = box(c, 10.8, 1.35, 2.9, 0.75, "acetoacetate", WRONG)
    f = box(c, 10.8, 4.2, 2.9, 0.75, "acetyl-" + COA, ACCENT)
    link(c, b, d, "B")
    link(c, e, f, "C")
    for x, up, t in ((1.6, False, "A"), (2.8, True, "D")):
        c.arrow((x, 1.85 if up else 3.7), (x, 3.7 if up else 1.85), color="ink", width=1.3)
        say(c, x + (0.3 if up else -0.3), 2.8, t)
