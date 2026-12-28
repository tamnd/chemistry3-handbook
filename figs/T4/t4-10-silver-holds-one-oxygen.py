"""T4, Chapter 10, fig:ole-silver-holds-one-oxygen. An idea of the silver in three frames, and the other fate below."""

from _t4_10 import ASH, FULL, GOOD, GREY, OXY, RIGHT, WRONG, arrow, bead, figure, page, says, small, words

H = 3.4
R = 0.2


def silver(c, x, y, n=7):
    for row in range(2):
        for k in range(n - row):
            bead(c, x + 0.23 + 0.46 * k + 0.23 * row, y - 0.4 * row, 0.23, GREY, 0.6)


@figure("t4-10-silver-holds-one-oxygen", size=(FULL, H), kind="drawing",
        alt="Three frames in a row with a surface of silver beads. An oxygen molecule lands and splits. An ethene comes to one of the oxygen atoms. A ring of "
            "two carbon atoms and one oxygen atom leaves. A fourth frame below shows an ethene that stays among many oxygen atoms and ends as carbon "
            "dioxide and water.")
def views(c):
    page(c, FULL, H)
    top = 4.95
    for k, name in enumerate(("1. oxygen lands", "2. one oxygen, one ethene", "3. the ring leaves")):
        x = 0.35 + 4.5 * k
        silver(c, x + 0.2, top)
        words(c, x + 1.85, 8.15, name)
        if k:
            arrow(c, [(x - 0.75, top + 0.3), (x + 0.05, top + 0.3)], colour="ink", width=1.4)
    y = top + 0.42
    small(c, 2.0, 7.3, "oxygen", R)
    arrow(c, [(1.85, 6.9), (1.35, 5.85)], colour=OXY)
    arrow(c, [(2.15, 6.9), (2.65, 5.85)], colour=OXY)
    for x in (1.25, 2.6):
        bead(c, x, y, R, OXY)
    for x in (5.75, 7.1):
        bead(c, x, y, R, OXY)
    small(c, 7.1, 6.85, "ethene", R)
    arrow(c, [(7.1, 6.5), (7.1, 5.75)], colour=GOOD)
    bead(c, 10.25, y, R, OXY)
    small(c, 11.6, 6.15, "ring", R)
    arrow(c, [(12.1, 6.5), (12.65, 7.3)], colour=RIGHT, width=1.6)
    # the other fate
    arrow(c, [(6.55, 4.05), (6.55, 3.3)], colour=WRONG, width=1.4)
    words(c, 6.75, 3.75, "stays too long", pos="right", colour=WRONG)
    silver(c, 4.9, 1.6)
    for x in (5.15, 5.75, 6.35, 7.0, 7.6):
        bead(c, x, 2.02, R, OXY)
    small(c, 6.35, 2.55, "ethene", R)
    arrow(c, [(8.3, 1.9), (9.2, 1.9)], colour=WRONG, width=1.4)
    for x, yy, t in ((10.1, 2.4, 10), (10.3, 1.4, -15)):
        small(c, x, yy, "dioxide", R, t)
    for x, yy in ((11.6, 2.45), (11.9, 1.5)):
        small(c, x, yy, "water", R)
    words(c, 2.4, 1.9, ["the other fate:", "it burns"], colour=WRONG)
    says(c, 13.2, 0.35, "drawn as an idea, not measured")
    assert ASH
