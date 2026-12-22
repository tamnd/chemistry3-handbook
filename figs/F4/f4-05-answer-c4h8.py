"""F4, Chapter 5, fig:ske-answer-c4h8. The five skeletons with the formula C4H8."""

import math

from _f4_skel import COUNT, MARK, bonds, page, ray, zigzag

from chb.figlib import WIDE, figure

L = 0.85


def ends(c, p):
    bonds(c, zigzag((p[0] - 1.1, p[1] - 0.2), 4, L), [(0, 1, 2, -1), (1, 2), (2, 3)])


def middle(c, p):
    bonds(c, zigzag((p[0] - 1.1, p[1] - 0.2), 4, L), [(0, 1), (1, 2, 2, 1), (2, 3)])


def branch(c, p):
    m = (p[0], p[1] - 0.1)
    bonds(c, [m, ray(m, 90, L), ray(m, 210, L), ray(m, -30, L)], [(0, 1, 2, 0), (0, 2), (0, 3)])


def square(c, p):
    a = L / 2
    bonds(c, [(p[0] - a, p[1] - a), (p[0] + a, p[1] - a), (p[0] + a, p[1] + a), (p[0] - a, p[1] + a)], [(0, 1), (1, 2), (2, 3), (3, 0)])


def triangle(c, p):
    r = L / math.sqrt(3)
    m = (p[0], p[1] - 0.35)
    at = [ray(m, 90, r), ray(m, 210, r), ray(m, -30, r)]
    bonds(c, [*at, ray(at[0], 90, L)], [(0, 1), (1, 2), (2, 0), (0, 3)])


@figure("f4-05-answer-c4h8", size=(WIDE, 1.45), aspect="auto", kind="drawing",
        alt="Five skeletons with four carbons. Three have a double line: at the end of a chain, in the middle of a chain, and between a corner "
            "with two ends and a third one. Two have a ring: a square, and a triangle with one line to an end.")
def answer_c4h8(c):
    page(c, WIDE, 1.45)
    for draw, x in zip((ends, middle, branch, square, triangle), (1.4, 3.85, 6.05, 8.1, 10.0), strict=True):
        draw(c, (x, 2.3))
    c.segment((7.15, 0.5), (7.15, 3.2), color="muted", width=0.8)
    c.text((3.7, 0.5), r"\strut one double line", color=COUNT)
    c.text((9.0, 0.5), r"\strut one ring", color=MARK)
