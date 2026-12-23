"""E1, Chapter 14, fig:day-lab-table. The table of the lab from above, and what is not on it."""

from _e1 import page
from _e1_14 import BLUE, IODINE, JUICE, STEEL, box, cross, say

from chb.figlib import FULL, figure, tint

COLOURS = "real"


def lying(c, x, y, letter, fill, length=1.5, r=0.13):
    """A syringe that lies on the table, with its tip to the left."""
    c.path([(x, y - r), (x + length, y - r), (x + length, y + r), (x, y + r)], closed=True, color="ink", width=0.8, fill="white")
    c.path([(x, y - r), (x + 0.45 * length, y - r), (x + 0.45 * length, y + r), (x, y + r)], closed=True, color=None, fill=fill)
    c.segment((x - 0.2, y), (x, y), color="ink", width=1.6)
    c.segment((x + length, y), (x + length + 0.45, y), color="ink", width=1.2)
    c.segment((x + length + 0.45, y - 0.2), (x + length + 0.45, y + 0.2), color="ink", width=1.6)
    say(c, x + length + 0.75, y, letter)


@figure("e1-14-table-for-the-lab", size=(FULL, 3.0), kind="drawing",
        alt="A table from above, under an open window. On it stands a tray with clear cups on white paper, four syringes with the letters V, J, I and W, a jar with the "
            "iodine stock, a jar with starch water and the closed bottle of tincture. Beside the tray are an open waste jar, a scale, a clock, glasses and gloves. A list says what is not there: a cleaning product, a flame, food, a small child.")
def table(c):
    page(c, FULL, 3.0)
    box(c, 0.1, 0.1, 9.9, 6.3, fill="#F3E9DA", width=1.0)
    c.segment((0.1, 7.0), (3.3, 7.0), color="ink", width=2.4)
    c.segment((6.7, 7.0), (9.9, 7.0), color="ink", width=2.4)
    for a, b in (((3.3, 7.0), (3.75, 7.55)), ((6.7, 7.0), (6.25, 7.55))):
        c.segment(a, b, color="#0284C7", width=2.0)
    say(c, 5.0, 6.95, "open window")
    c.rounded_rect(0.35, 1.75, 7.7, 6.05, 0.2, color="ink", width=1.1, fill="#DDE3EA")
    box(c, 0.6, 3.1, 4.0, 5.8, width=0.6)
    fills = ("white", tint("#0284C7", 0.8), JUICE, "#F7D98A", JUICE, tint(BLUE, 0.4))
    for k, fill in enumerate(fills):
        x, y = 1.15 + 1.12 * (k % 3), 5.15 - 1.35 * (k // 3)
        c.circle((x, y), 0.46, color="ink", width=1.0, fill=fill)
    say(c, 2.2, 2.75, "cups on white paper")
    for k, (letter, fill) in enumerate((("V", "#FBF3D0"), ("J", JUICE), ("I", IODINE), ("W", tint("#0284C7", 0.75)))):
        lying(c, 4.45, 5.6 - 0.55 * k, letter, fill)
    for x, fill, words in ((4.65, tint(IODINE, 0.2), "iodine"), (5.85, "#F4F4F0", "starch")):
        c.circle((x, 3.15), 0.42, color="ink", width=1.1, fill=fill)
        say(c, x, 2.5, words)
    c.circle((7.02, 3.15), 0.26, color="ink", width=1.0, fill="#374151")
    say(c, 6.98, 2.5, "tincture")
    c.rounded_rect(7.9, 4.2, 9.6, 6.0, 0.12, color="ink", width=1.0, fill=STEEL)
    box(c, 8.2, 4.35, 9.3, 4.75, width=0.6)
    say(c, 8.75, 5.35, "scale")
    c.circle((8.75, 3.2), 0.6, color="ink", width=1.0, fill="white")
    c.path([(8.75, 3.62), (8.75, 3.2), (9.05, 3.05)], color="ink", width=1.3)
    say(c, 8.75, 2.3, "clock")
    for x in (1.0, 3.3):
        for s in (-1, 1):
            c.circle((x + 0.36 * s, 1.15), 0.28, color="ink", width=1.2, fill="#EAF3FA")
        c.segment((x - 0.08, 1.15), (x + 0.08, 1.15), color="ink", width=1.2)
    say(c, 2.15, 0.5, "glasses, two pairs")
    c.circle((4.85, 1.2), 0.42, color="ink", width=1.1, fill=tint(BLUE, 0.6))
    say(c, 4.85, 0.5, "waste jar")
    for x in (6.0, 7.0, 8.2, 9.2):
        c.rounded_rect(x - 0.24, 0.9, x + 0.24, 1.35, 0.1, color="ink", width=0.8, fill="#A7C7E7")
        for k in range(4):
            c.segment((x - 0.18 + 0.12 * k, 1.35), (x - 0.18 + 0.12 * k, 1.58), color="#5B87B5", width=2.4)
    say(c, 7.6, 0.5, "gloves, two pairs")
    say(c, 11.7, 5.95, "not on this table")
    for k, words in enumerate(("cleaning product", "flame", "food", "small child")):
        cross(c, (10.4, 5.1 - 0.95 * k), 0.13)
        say(c, 10.75, 5.1 - 0.95 * k, words, pos="right")
