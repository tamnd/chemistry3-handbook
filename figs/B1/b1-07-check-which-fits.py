"""B1, Chapter 7, fig:enz-check-fits. A pocket with an oily corner, an N-H and a minus charge, and four molecules on paper at pH 7.4."""

from _b1 import MINUS, OILY, POLAR, PROTEIN, STRUT, page, tint
from _b1_07 import bond, letter
from chb.figlib import FULL, figure

INK = "ink"


def words(c, p, t, left=False, w=0.11, colour=INK):
    c.label((p[0] + (w if left else -w), p[1]), rf"\mathrm{{{t}}}", pos="left" if left else "right", color=colour, gap=0)


def molecule(c, x, y, left, top, right):
    """A chain of five places: left and right are the letters at its two ends. top is 1 for a C=O beside the left end that points up, -1 for one in
    the middle that points down, and 0 for none."""
    p = [(x + 0.41 * i, y - 0.25 * (i % 2 == 0)) for i in range(-2, 3)]
    for a, b in zip(p, p[1:]):
        bond(c, a, b, 1, (0.17 if a is p[0] else 0, 0.17 if b is p[-1] else 0))
    words(c, p[0], left, left=True)
    words(c, p[-1], right)
    if top:
        k, s = (1, 1) if top > 0 else (2, -1)
        q = (p[k][0], p[k][1] + 0.62 * s)
        bond(c, p[k], q, 2, (0, 0.17))
        letter(c, q, "O")


@figure("b1-07-check-which-fits", size=(FULL, 2.5), kind="structure",
        alt="Above, a pocket with an oily corner on the left, an N H that points down in the middle, and a minus charge on the right. Below, four molecules, a to d. Each has "
            "a chain of carbon atoms. a: CH3 on the left, a C=O that points up, and COO minus on the right. b: CH3, no C=O, and NH3 plus. c: CH3, a C=O that points up, and NH3 "
            "plus. d: NH3 plus on the left, a C=O that points down, and CH3 on the right.")
def draw(c):
    page(c, FULL, 2.5)
    x, y = 6.73, 4.0
    c.polygon([(x - 3.2, y - 0.2), (x - 1.75, y - 0.2), (x - 1.75, y + 1.25), (x + 1.95, y + 1.25), (x + 1.95, y - 0.2), (x + 3.2, y - 0.2), (x + 3.2, y + 2.1),
               (x - 3.2, y + 2.1)], fill=tint(PROTEIN, 0.8), color=PROTEIN, width=0.9)
    c.path([(x - 1.68, y - 0.1), (x - 1.68, y + 1.18), (x - 0.95, y + 1.18)], color=OILY, width=3.2)
    c.text((x - 1.95, y + 0.55), STRUT + "oily", pos="left", color=OILY, gap=0)
    n, h = (x - 0.5, y + 1.55), (x - 0.5, y + 1.02)
    letter(c, n, "N", POLAR)
    letter(c, h, "H", POLAR)
    bond(c, n, h, 1, (0.16, 0.14), POLAR)
    c.circle((x + 1.95, y + 0.35), 0.27, fill=tint(MINUS, 0.8), color=MINUS, width=1.0)
    c.segment((x + 1.8, y + 0.35), (x + 2.1, y + 0.35), color=MINUS, width=1.6)
    for k, (left, top, right) in enumerate((("H_3C", 1, "COO^-"), ("H_3C", 0, "NH_3^+"), ("H_3C", 1, "NH_3^+"), ("{}^+H_3N", -1, "CH_3"))):
        u = 1.68 + 3.37 * k
        molecule(c, u, 1.95, left, top, right)
        c.text((u, 0.5), STRUT + r"\textit{%s}" % "abcd"[k])
