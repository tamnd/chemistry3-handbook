"""O1, Chapter 6, fig:mir-helper. Two hands of an acid take one hand of a base: the two salts are not mirror images."""

from _o1_06 import GREY, ONE, OTHER, beaker, broad, grey, page, plane, tint, words

from chb.figlib import FULL, figure

BASE = "#6D28D9"


def flag(c, x, y, m, s=1.0):
    """One hand of the acid: a flag that points to the right (D) or to the left (L)."""
    colour = ONE if m == 1 else OTHER
    pts = [(-0.3, 0.32), (0.12, 0.32), (0.42, 0.0), (0.12, -0.32), (-0.3, -0.32)]
    c.path([(x + m * s * a, y + s * b) for a, b in pts], closed=True, fill=tint(colour, 0.35), color="ink", width=0.8)
    words(c, x - 0.02 * m, y, "D" if m == 1 else "L")


def helper(c, x, y, s=1.0):
    """The base: a block with a step at its right side. It has one form only."""
    pts = [(-0.38, 0.32), (0.38, 0.32), (0.38, 0.02), (0.12, 0.02), (0.12, -0.32), (-0.38, -0.32)]
    c.path([(x + s * a, y + s * b) for a, b in pts], closed=True, fill=tint(BASE, 0.6), color="ink", width=0.8)
    words(c, x - 0.14 * s, y + 0.02, "Q")


def salt(c, x, y, m):
    helper(c, x - 0.36 * m, y, 0.85)
    flag(c, x + 0.36 * m, y, m, 0.85)


@figure("o1-06-apart-with-a-helper", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="A left and a right flag, L and D, are mirror images. Each takes one block Q, which has one form only. The two pairs are different things. "
            "One salt lies as crystals on the floor of a beaker, and the other stays in the solution.")
def apart(c):
    page(c, FULL, 2.35)
    beaker(c, 1.75, 1.75, 3.0, 2.6, 2.0)
    for x, y, m in ((0.85, 2.2, 1), (2.0, 2.35, -1), (1.05, 3.15, -1), (2.45, 3.2, 1)):
        flag(c, x, y, m, 0.9)
    words(c, 1.75, 1.2, "L and D, mirror images")
    grey(c, 1.75, 0.7, "same solubility")
    helper(c, 4.45, 4.35)
    grey(c, 4.45, 4.95, "one hand of a base")
    broad(c, (3.75, 2.95), (5.15, 2.95), 0.3)
    c.segment((4.45, 3.9), (4.45, 3.3), color="muted", width=1.0, arrow="->")
    beaker(c, 7.35, 1.75, 3.6, 2.6, 2.0)
    for x, y in ((6.45, 2.12), (8.25, 2.12)):
        c.rounded_rect(x - 0.86, y - 0.34, x + 0.86, y + 0.34, 0.05, fill="white", color="muted", width=0.8)
        salt(c, x, y, -1)
    salt(c, 6.5, 3.25, 1)
    salt(c, 8.2, 3.2, 1)
    words(c, 7.35, 1.2, "two different salts")
    grey(c, 7.35, 0.7, "different solubility")
    broad(c, (9.45, 2.95), (10.6, 2.95), 0.3)
    grey(c, 10.05, 3.55, "filter")
    salt(c, 12.0, 3.75, 1)
    words(c, 12.0, 3.2, "in the liquid", ONE)
    salt(c, 12.0, 2.3, -1)
    words(c, 12.0, 1.75, "on the paper", OTHER)
    grey(c, 11.7, 0.7, "then Q is taken away")
