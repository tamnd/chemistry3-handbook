"""M1, Chapter 12, fig:rop-answer-new-ring. Cycloocta-1,5-diene, its two pieces and the chain."""

from _m1_12 import FULL, GREY, ONE, W, WRONG, brackets, draw, figure, math, page, words

H = math.sqrt(3) / 2
EIGHT = {1: (0, 1), 2: (0, 0), 3: (0.707, -0.707), 4: (1.707, -0.707), 5: (2.414, 0), 6: (2.414, 1), 7: (1.707, 1.707), 8: (0.707, 1.707)}


@figure("m1-12-answer-new-ring", size=(FULL, 1.5), kind="structure",
        alt="Left, the ring with a cut through each of its two double bonds. Middle, two equal pieces of four carbon atoms with a half of a double bond at each end. Right, the chain with a bracket round four carbon atoms.")
def f(c):
    page(c, FULL, 1.5)
    b, y = 0.6, 1.9
    draw(c, "[CH:1]1=[CH:2][CH2:3][CH2:4][CH:5]=[CH:6][CH2:7][CH2:8]1", EIGHT, 0.65, y + 0.3, bond=b)
    c.segment((0.25, y), (2.5, y), color=WRONG, width=1.6, dash="dashed")
    c.arrow((2.85, y), (3.55, y), color="ink", width=1.3)
    for dy in (0.55, -0.75):
        xy = {k: (H * (k - 1), 0.5 * ((k - 1) % 2)) for k in range(1, 5)} | {9: (-0.5 * H, 0.25), 10: (3.5 * H, 0.25)}
        _, at = draw(c, "[CH2:9]=[CH:1][CH2:2][CH2:3][CH:4]=[CH2:10]", xy, 4.3, y + dy, bond=b)
        for k in (9, 10):
            c.circle(at(k), 0.07, fill=WRONG, color=WRONG)
    c.arrow((6.7, y), (7.4, y), color="ink", width=1.3)
    n = 10
    smiles = "[CH3:1][CH:2]=[CH:3][CH2:4][CH2:5][CH:6]=[CH:7][CH2:8][CH2:9][CH3:10]"
    x = 8.1
    _, at = draw(c, smiles, {k: (H * (k - 1), 0.5 * ((k - 1) % 2)) for k in range(1, n + 1)}, x, y - 0.15, bond=b)
    left, right = (at(4)[0] + at(5)[0]) / 2, (at(8)[0] + at(9)[0]) / 2
    brackets(c, left, y - 0.6, right, y + 0.65)
    words(c, (left + right) / 2, y - 1.05, "one unit", ONE)
    words(c, 1.35, 0.3, "two cuts", GREY)
    words(c, 5.1, 0.3, "two equal pieces", GREY)
    assert W
