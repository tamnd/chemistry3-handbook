"""S14, Chapter 5, fig:une-where-the-rule-fails. What the school rule foretells for three substances, and what you find."""

from _s14 import table
from _s14_05 import MARK, ball, lean, page, pair, stick, words
from chb.figlib import FULL, elements, figure, tint

assert [abs(lean(*p)) for p in (("H", "F"), ("Si", "F"), ("Cu", "Cu"))] == [1.78, 2.08, 0]


def lattice(plus, minus):
    """A corner of the lattice of ions that the rule foretells."""
    def cell(c, x, y):
        for i in range(3):
            for j in range(3):
                s = (i + j) % 2
                q = (x - 0.95 + 0.34 * (i - 1), y + 0.34 * (j - 1))
                c.circle(q, 0.17 if s else 0.13, fill="#" + elements.element(minus if s else plus).fill, color="ink", width=0.6)
        words(c, (x - 0.3, y), "a lattice of ions", size="footnotesize", pos="right")
    return cell


def shared(c, x, y):
    for s in (-1, 1):
        ball(c, (x - 0.95 + 0.42 * s, y), "Cu", 0.27)
    pair(c, (x - 0.95, y), 0, MARK, gap=0.1)
    words(c, (x - 0.1, y + 0.2), "an equal pair,", size="footnotesize", pos="right")
    words(c, (x - 0.1, y - 0.22), r"as in $\mathrm{Cl_2}$", size="footnotesize", pos="right")


def hf(c, x, y):
    for u, v in ((-2.0, 0.24), (-1.35, -0.27)):
        stick(c, (x + u - 0.17, y + v), (x + u + 0.2, y + v))
        ball(c, (x + u + 0.2, y + v), "F", 0.2, "none")
        ball(c, (x + u - 0.17, y + v), "H", 0.14, "none")
    words(c, (x - 0.85, y + 0.2), "molecules;", size="footnotesize", pos="right")
    words(c, (x - 0.85, y - 0.22), "HF boils at 20 °C", size="footnotesize", pos="right")


def sif4(c, x, y):
    o = (x - 1.65, y)
    for u, v in ((0.38, 0.3), (-0.38, 0.3), (0.38, -0.3), (-0.38, -0.3)):
        stick(c, o, (o[0] + u, o[1] + v))
        ball(c, (o[0] + u, o[1] + v), "F", 0.17, "none")
    ball(c, o, "Si", 0.22, "none")
    words(c, (x - 0.85, y + 0.2), "molecules;", size="footnotesize", pos="right")
    words(c, (x - 0.85, y - 0.22), "a gas above -86 °C".replace("-86", "$-86$"), size="footnotesize", pos="right")


def metal(c, x, y):
    c.path([(x - 2.15, y - 0.3), (x - 1.35, y - 0.3), (x - 1.1, y + 0.05), (x - 1.1, y + 0.35), (x - 1.9, y + 0.35), (x - 2.15, y)], closed=True,
           fill=tint("#B4532A", 0.25), color="ink", width=0.8)
    words(c, (x - 0.85, y + 0.2), "a metal that", size="footnotesize", pos="right")
    words(c, (x - 0.85, y - 0.22), "conducts", size="footnotesize", pos="right")


@figure("s14-05-where-the-rule-fails", size=(FULL, 2.2), kind="drawing",
        alt="A table with three rows. HF, difference 1.78: the rule foretells a lattice of ions, and you find molecules. SiF4, difference 2.08: the rule "
            "foretells a lattice of ions, and you find molecules. Copper, difference 0: the rule foretells an equal pair, and you find a metal.")
def fails(c):
    page(c, FULL, 2.2)
    rows = [["HF", "$1.78$", lattice("H", "F"), hf], ["$\\mathrm{SiF_4}$", "$2.08$", lattice("Si", "F"), sif4], ["copper", "$0$", shared, metal]]
    table(c, 0.25, 5.35, [1.7, 2.1, 4.35, 4.8], rows, ["substance", "difference", "the rule foretells", "you find"], high=1.45, head=0.62)
