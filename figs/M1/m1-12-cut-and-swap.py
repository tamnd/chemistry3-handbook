"""M1, Chapter 12, fig:rop-cut-and-swap. From cyclooctene to its chain: cut, straighten, join."""

from _m1_12 import FULL, GREY, ONE, W, WRONG, brackets, draw, figure, math, page, words

H = math.sqrt(3) / 2
EIGHT = {1: (0, 1), 2: (0, 0), 3: (0.707, -0.707), 4: (1.707, -0.707), 5: (2.414, 0), 6: (2.414, 1), 7: (1.707, 1.707), 8: (0.707, 1.707)}
RING = "[CH:1]1=[CH:2][CH2:3][CH2:4][CH2:5][CH2:6][CH2:7][CH2:8]1"


def zigzag(n):
    """n carbon atoms in a row whose atoms 2 and 3, 10 and 11, 18 and 19 have a double bond."""
    smiles = "".join(("=" if k % 8 == 3 else "") + ("[CH3:%d]" if k in (1, n) else "[CH:%d]" if k % 8 in (2, 3) else "[CH2:%d]") % k for k in range(1, n + 1))
    return smiles, {k: (H * (k - 1), 0.5 * ((k - 1) % 2)) for k in range(1, n + 1)}


@figure("m1-12-cut-and-swap", size=(FULL, 2.4), kind="mechanism",
        alt="Above left, the ring of cyclooctene with a cut through its double bond. Above right, the ring as a straight piece of eight carbon atoms with a half of a double bond at each end. Below, two such pieces in a chain, with a double bond between them and a bracket round one piece.")
def f(c):
    page(c, FULL, 2.4)
    b = 0.62
    draw(c, RING, EIGHT, 1.6, 4.3, bond=b)
    c.segment((1.1, 3.99), (2.1, 3.99), color=WRONG, width=1.6, dash="dashed")
    words(c, 0.9, 3.99, r"\textbf{1}", WRONG)
    c.arrow((4.0, 4.0), (5.0, 4.0), color="ink", width=1.3)
    words(c, 4.5, 4.35, r"\textbf{2}", WRONG)
    x, y = 6.8, 3.85
    places = {k: (H * (k - 1), 0.5 * ((k - 1) % 2)) for k in range(1, 9)}
    places |= {9: (-0.5 * H, 0.25), 10: (7.5 * H, 0.25)}            # a half of a double bond at each end
    _, at = draw(c, "[CH2:9]=[CH:1]" + "".join(f"[CH2:{k}]" for k in range(2, 8)) + "[CH:8]=[CH2:10]", places, x, y, bond=b)
    for k in (9, 10):
        c.circle(at(k), 0.07, fill=WRONG, color=WRONG)
    words(c, x + 3.5 * H * b, 3.15, "the same eight atoms in a row", GREY)
    c.arrow((9.0, 2.85), (9.0, 2.35), color="ink", width=1.3)
    words(c, 9.35, 2.6, r"\textbf{3}", WRONG)
    smiles, xy = zigzag(20)
    x, y = 1.6, 1.25
    _, at = draw(c, smiles, xy, x, y, bond=b)
    left, right = (at(2)[0] + at(3)[0]) / 2, (at(10)[0] + at(11)[0]) / 2
    brackets(c, left, y - 0.35, right, y + 0.65)
    words(c, (left + right) / 2, 0.45, "one unit", ONE)
    assert W
