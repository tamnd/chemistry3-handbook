"""P2, Chapter 6, fig:fas-three-views-clock. The clock in three views, before and after the switch."""

from _p2_06 import STARCH, cells, iodide, iodine, vitamin

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import chem as ch

IONS, VITC_START = 8, 4          # the third mixture of 2019 has 2.1 iodine atoms for each molecule of vitamin C
MAKES = ch.equation({"I-": 2, "H2O2": 1, "H+": 2}, {"I2": 1, "H2O": 2})
TAKES = ch.equation({"I2": 1, "C6H8O6": 1}, {"I-": 2, "H+": 2, "C6H6O6": 1})


def glass(c, x, y, colour, k, words):
    c.path([(x, y + 4.6), (x, y), (x + 4.4, y), (x + 4.4, y + 4.6)], color=None, fill=tint(colour, k), closed=True,
           layer=BACK)
    c.segment((x, y + 4.6), (x + 4.4, y + 4.6), color="muted", width=0.5)
    c.path([(x - 0.15, y + 6), (x, y + 5.8), (x, y), (x + 4.4, y), (x + 4.4, y + 5.8), (x + 4.55, y + 6)], width=1.0)
    c.text((x + 2.2, y - 0.75), words)


def box(c, x, y, used, seed):
    """The box after `used` molecules of vitamin C are gone, and one iodine molecule more when none is left."""
    left, free = VITC_START - used, 1 if used == VITC_START else 0
    c.rounded_rect(x, y, x + 8, y + 6, 0.3, color="muted", width=0.6)
    at = cells(x + 0.1, y + 0.1, x + 7.9, y + 5.9, 5, 3, seed)
    signs = [vitamin] * left + [lambda c, p: vitamin(c, p, used=True)] * used + [iodine] * free
    signs += [iodide] * (IONS - 2 * free)
    for p, sign in zip(at, signs, strict=False):
        sign(c, p)


def two_lines(c, x, y, equation, colour="ink"):
    left, right = equation.split("\\longrightarrow")
    c.label((x, y + 0.6), left, pos="right", gap=0, color=colour)
    c.label((x + 0.9, y - 0.6), "\\longrightarrow" + right, pos="right", gap=0, color=colour)


@figure("p2-06-three-views-clock", size=(FULL, 3.55), kind="three-views",
        alt="Two rows of three pictures. Before the switch: a clear glass; a box with iodide ions and two molecules of "
            "vitamin C that are left; the equation that makes iodine and the equation that takes it away. After the "
            "switch: a dark blue glass; the vitamin C is used and one iodine molecule stays; the second equation is "
            "struck out.")
def three_views_clock(c):
    ch.conserved({"I-": 2, "H2O2": 1, "H+": 2}, {"I2": 1, "H2O": 2})
    for x, words in ((3.2, "what you see"), (12.0, "what the particles do"), (22.6, "what the symbols say")):
        c.text((x, 17.6), words)
    for y, used, colour, k, words in ((10, 2, "muted", 0.92, "before: clear"), (1.2, 4, STARCH, 0.12, "after: blue")):
        glass(c, 1, y, colour, k, words)
        box(c, 8, y, used, 4)
        two_lines(c, 18, y + 4.4, MAKES)
        two_lines(c, 18, y + 1.2, TAKES, "muted" if used == VITC_START else "ink")
    c.segment((17.8, 1.5), (27.6, 3.3), color="ink", width=0.8)
    c.text((18, -0.1), "no vitamin C is left", pos="right", gap=0)
    c.text((12, 9.25), "not to scale", color="muted")
    y = -2.0
    for x, sign, words in ((2.2, iodide, "iodide"), (8.0, iodine, "iodine"), (14.0, vitamin, "vitamin C"),
                           (20.6, lambda c, p: vitamin(c, p, used=True), "vitamin C, used")):
        sign(c, (x, y))
        c.text((x + 0.55, y), words, pos="right")
