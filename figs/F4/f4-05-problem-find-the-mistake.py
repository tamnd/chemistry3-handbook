"""F4, Chapter 5, fig:ske-problem-mistakes. Six drawings, each with one mistake, for a problem."""

import numpy as np
from _f4_skel import MARK, bonds, hexagon, page, ray, zigzag

from chb.figlib import FULL, elements, figure

RED, BLUE = elements.word_colour("O"), elements.word_colour("N")
RING = [(k, (k + 1) % 6, *((2, 1) if k % 2 == 0 else ())) for k in range(6)]


def to_letter(c, p, q, gap=0.2):
    """A line from p that stops before the letter at q."""
    p, q = np.array(p, float), np.array(q, float)
    c.segment(p, q - gap * (q - p) / np.hypot(*(q - p)), width=1.0)


def one(c, p):
    """A ring with three double lines and a second double line, to O, at one corner: five bonds."""
    at = hexagon((p[0], p[1] - 0.2), 0.72)
    bonds(c, at, RING)
    q = ray(at[0], 90, 0.72)
    bonds(c, [at[0], ray(at[0], 90, 0.52)], [(0, 1, 2, 0)])
    c.label(q, r"\mathrm{O}", pos="center", color=RED)


def two(c, p):
    """A chain with N in it and no H on the N."""
    at = zigzag((p[0] - 1.25, p[1] - 0.2), 5, up=False)
    m = at[2]
    bonds(c, at, [(0, 1), (3, 4)])
    to_letter(c, at[1], m)
    to_letter(c, at[3], m)
    c.label(m, r"\mathrm{N}", pos="center", color=BLUE)


def three(c, p):
    """A straight line where butane is meant."""
    c.segment((p[0] - 1.1, p[1]), (p[0] + 1.1, p[1]), width=1.0)


def four(c, p):
    """A carboxylic acid whose single-bonded O has nothing else, and no charge."""
    a = (p[0] - 0.1, p[1] - 0.2)
    bonds(c, [ray(a, 210), a, ray(a, 90, 0.5)], [(0, 1), (1, 2, 2, 0)])
    c.label(ray(a, 90, 0.72), r"\mathrm{O}", pos="center", color=RED)
    to_letter(c, a, ray(a, -30, 0.75))
    c.label(ray(a, -30, 0.75), r"\mathrm{O}", pos="center", color=RED)


def five(c, p):
    """A plain hexagon where benzene is meant."""
    bonds(c, hexagon(p, 0.72), [(k, (k + 1) % 6) for k in range(6)])


def six(c, p):
    """An end of a chain drawn with a letter H, where a methyl group is meant."""
    at = zigzag((p[0] - 1.1, p[1] - 0.2), 4)
    bonds(c, at, [(0, 1), (1, 2)])
    to_letter(c, at[2], at[3])
    c.label(at[3], r"\mathrm{H}", pos="center")


SIX = ((one, r"\mathrm{C_6H_6O}"), (two, r"\mathrm{C_4H_{11}N}"), (three, r"\mathrm{C_4H_{10}}"),
       (four, r"\mathrm{C_2H_4O_2}"), (five, r"\mathrm{C_6H_6}"), (six, r"\mathrm{C_4H_{10}}"))


@figure("f4-05-problem-find-the-mistake", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Six drawings, each with the formula that its writer meant. 1: a benzene ring with a double line to O at one corner, C6H6O. 2: two "
            "carbons, N, two carbons in a zigzag with a bare N, C4H11N. 3: one straight line, C4H10. 4: an end, a corner with a double line to O "
            "and a single line to a bare O, C2H4O2. 5: a plain hexagon, C6H6. 6: a zigzag of two lines and a third one to a letter H, C4H10.")
def problem_find_the_mistake(c):
    page(c, FULL, 2.75)
    for k, (draw, tex) in enumerate(SIX):
        x, y = 2.35 + 4.4 * (k % 3), 5.55 if k < 3 else 2.05
        draw(c, (x, y))
        c.text((x - 1.95, y + 0.95), rf"\strut \textbf{{{k + 1}}}", color=MARK)
        c.label((x, y - 1.5), tex, pos="center", color="mutedtext")
