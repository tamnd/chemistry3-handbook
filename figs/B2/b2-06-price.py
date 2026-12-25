"""B2, Chapter 6: where the ATP is made, the sugar for the same work, and the energy that is left in the products."""

from _b2_06 import (
    ALCOHOL,
    BURNED,
    CO2,
    ELECTRON,
    FERMENTED,
    FULL,
    GREY,
    HEAT,
    INK,
    LACTATE,
    PHOSPHATE,
    RIGHT,
    SUGAR,
    Plot,
    atp,
    card,
    figure,
    near,
    need,
    page,
    rect,
    sugar,
    tint,
    tray,
    words,
)


@figure("b2-06-what-gives-what", size=(FULL, 3.0), kind="drawing",
        alt="A line with the ten steps of glycolysis from glucose to pyruvate. One ATP goes in at step 1 and one at step 3. Two trays are loaded at step 6. Two ATP come out at step 7 and two at step 10. "
            "After pyruvate the way forks: to two ethanol with carbon dioxide, and to two lactate. On both branches two trays are emptied, and no ATP stands there.")
def gives(c):
    page(c, FULL, 3.0)
    y, xs = 4.0, [0.9 + 0.86 * k for k in range(11)]
    c.arrow((0.45, y), (xs[10] + 0.05, y), color=SUGAR, width=2.0)
    words(c, 0.1, 4.55, "glucose", SUGAR, "right")
    words(c, 9.75, 4.55, "2 pyruvate", INK)
    for k in range(10):
        x = xs[k] + 0.35
        c.circle((x, y), 0.25, fill="white", color=SUGAR, width=1.1)
        words(c, x, y, str(k + 1), size="footnotesize")
    at = {k: xs[k - 1] + 0.35 for k in range(1, 11)}
    for k in (1, 3):
        c.arrow((at[k], 5.55), (at[k], 4.4), color=PHOSPHATE, width=1.4)
        atp(c, at[k], 5.95, 0.27, "")
    words(c, (at[1] + at[3]) / 2, 6.75, "2 ATP in", PHOSPHATE)
    for k in (7, 10):
        c.arrow((at[k], 3.6), (at[k], 2.5), color=PHOSPHATE, width=1.4)
        for s in (-0.3, 0.3):
            atp(c, at[k] + s, 2.05, 0.25, "")
        words(c, at[k], 1.45, "2 out", PHOSPHATE)
    c.arrow((at[6], 4.4), (at[6], 5.5), color=ELECTRON, width=1.4)
    for s in (-0.32, 0.32):
        tray(c, at[6] + s, 5.95, True, r=0.26, words="")
    words(c, at[6], 6.75, "2 trays loaded", ELECTRON)
    for y1, said, ink in ((6.2, "2 ethanol", ALCOHOL), (1.6, "2 lactate", LACTATE)):
        c.path([(10.35, y + (0.2 if y1 > y else -0.2)), (11.0, y1 - (0.4 if y1 > y else -0.4)), (11.35, y1)], color=ink, width=1.8, arrow="->")
        words(c, 12.35, y1, said, ink)
    words(c, 12.35, 6.75, CO2 + " leaves", GREY, size="footnotesize")
    for y1 in (5.2, 2.7):
        for s in (-0.32, 0.32):
            tray(c, 12.1 + s, y1, False, r=0.24, words="")
    words(c, 12.1, 4.2, "trays", ELECTRON, size="footnotesize")
    words(c, 12.1, 3.75, "emptied", ELECTRON, size="footnotesize")
    c.segment((10.3, 0.85), (10.3, 0.35), color=GREY, width=0.8)
    words(c, 10.1, 0.6, "all the ATP is made on this side", PHOSPHATE, "left")
    words(c, 10.5, 0.6, "none on this side", GREY, "right")


@figure("b2-06-same-work-more-sugar", size=(FULL, 2.5), kind="graph",
        alt="Two roads to 60 ATP. Above, without oxygen, thirty hexagons of glucose. Below, with oxygen, two hexagons.")
def two_roads(c):
    page(c, FULL, 2.5)
    near(60 / FERMENTED, 30, 0)
    near(60 / BURNED, 2, 0)
    for y0, y1, count, said, ink in ((2.35, 6.1, 30, "without oxygen", HEAT), (0.2, 2.1, 2, "with oxygen", RIGHT)):
        card(c, 0.1, y0, 13.3, y1, ink, tint(ink, 0.96))
        mid = (y0 + y1) / 2
        words(c, 0.35, mid + 0.25, said, ink, "right")
        words(c, 0.35, mid - 0.3, f"{count} glucose", SUGAR, "right")
        for k in range(count):
            sugar(c, 3.75 + 0.66 * (k % 10), (mid + 0.95 - 0.95 * (k // 10)) if count > 2 else mid, 0.27)
        c.arrow((10.35, mid), (11.35, mid), color=INK, width=1.6)
        words(c, 12.3, mid, "60 ATP", PHOSPHATE)


@figure("b2-06-half-the-air", size=(FULL, 2.7), kind="graph",
        alt="Glucose for 60 ATP against the share of the glucose that is burned, from 0 to 100 percent. The curve starts at 30, falls to 12.5 at 10 percent, and flattens out towards 2 at 100 percent.")
def air(c):
    page(c, FULL, 2.7)
    p = Plot(c, (1.2, 1.25, 12.9, 5.95), (0, 100), (0, 32))
    p.axes(range(0, 101, 20), (0, 10, 20, 30), "share of the glucose that is burned, percent", "glucose for 60 ATP", grid=True)
    xs = [100 * (k / 200) ** 2 for k in range(201)]
    p.points(xs, [need(x / 100) for x in xs], SUGAR, 2.0)
    for x, said, dx, dy in ((0, "30, none burned", 2, 0.6), (10, "12.5, one in ten burned", 2.5, 1.6), (100, "2", -1.0, 2.2)):
        p.dots([x], [need(x / 100)], 2.8, HEAT)
        p.text(x + dx, need(x / 100) + dy, said, HEAT, "right" if dx > 0 else "center")
    words(c, 12.9, 5.6, "computed", GREY, "left")


@figure("b2-06-check-same-work", size=(FULL, 2.5), kind="graph",
        alt="Bars of the glucose that three cells use for 60 millimoles of ATP. A: 2 burned. B: 30 fermented. C: 1 burned and 15 fermented.")
def cells(c):
    page(c, FULL, 2.5)
    p = Plot(c, (3.0, 1.2, 12.6, 5.6), (0, 32), (0, 3))
    p.axes((0, 10, 20, 30), (), "glucose used, mmol", "", left=False)
    for k, (name, burned, rest) in enumerate((("cell A", 2, 0), ("cell B", 0, 30), ("cell C", 1, 15))):
        near(burned * BURNED + rest * FERMENTED, 60, 0)
        y = p.v(2.5 - k)
        words(c, 2.7, y, name, pos="left")
        for a, b, ink in ((0, burned, RIGHT), (burned, burned + rest, HEAT)):
            if b > a:
                rect(c, p.u(a), y - 0.42, p.u(b), y + 0.42, tint(ink, 0.35), ink, 0.8)
        words(c, p.u(burned + rest) + 0.2, y, {0: "2", 1: "30", 2: "1 and 15"}[k], pos="right")
    for y, said, ink in ((5.3, "burned", RIGHT), (4.8, "fermented", HEAT)):
        rect(c, 10.4, y - 0.13, 10.75, y + 0.13, tint(ink, 0.35), ink, 0.8)
        words(c, 10.95, y, said, pos="right")


# kJ/mol: glucose as in the whole volume, ethanol from its heat and from standard entropies in J/(mol K)
GLUCOSE = 2883
TWO_LACTATE = GLUCOSE - 185
SPREAD = 2 * 213.8 + 3 * 69.95 - 160 - 3 * 205.15
TWO_ETHANOL = 2 * (1367 + 0.29815 * SPREAD)
near(TWO_LACTATE / GLUCOSE, 0.94, 2)
near(TWO_ETHANOL / GLUCOSE, 0.92, 2)
near(TWO_ETHANOL / 2, 1326, 0)


@figure("b2-06-fuel-left-in-lactate", size=(FULL, 2.2), kind="graph",
        alt="Three bars of Gibbs energy with oxygen for one mole of glucose: glucose 2883 kilojoules, two lactate 2698, which is 94 percent, and two ethanol about 2650, which is 92 percent.")
def fuel(c):
    page(c, FULL, 2.2)
    p = Plot(c, (2.9, 1.2, 11.2, 5.3), (0, 3000), (0, 3))
    p.axes((0, 1000, 2000, 3000), (), "Gibbs energy that is left, kJ for each mole of glucose", "", left=False)
    for k, (name, value, said, ink) in enumerate((("glucose", GLUCOSE, "2883", SUGAR), ("2 lactate", TWO_LACTATE, "2698, 94 percent", LACTATE), ("2 ethanol", TWO_ETHANOL, "2650, 92 percent", ALCOHOL))):
        y = p.v(2.5 - k)
        words(c, 2.7, y, name, ink, "left")
        rect(c, p.u(0), y - 0.4, p.u(value), y + 0.4, tint(ink, 0.5), ink, 0.9)
        words(c, p.u(0) + 0.3, y, said, pos="right")
        if value < GLUCOSE:
            rect(c, p.u(value), y - 0.4, p.u(GLUCOSE), y + 0.4, "white", GREY, 0.7)
    words(c, p.u(GLUCOSE) + 0.2, p.v(1), "used up", GREY, "right")
