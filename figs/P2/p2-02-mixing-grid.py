"""P2, Chapter 2, fig:sol-mixing-grid. Four liquids of the kitchen, each with each. What the rules predict, not a photograph."""

from _p2_02 import tint

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

NAMES = ("Epsom salt", "washing soda", "baking soda", "citric acid")
SOLID_PAIR = {("Epsom salt", "washing soda")}
GAS_PAIRS = {("washing soda", "citric acid"), ("baking soda", "citric acid")}
PLATE, DROP = "#33506B", "#5F8FB5"


def outcome(a, b):
    pair = {(a, b), (b, a)}
    return "cloud" if pair & SOLID_PAIR else "foam" if pair & GAS_PAIRS else "clear"


GRID = {(a, b): outcome(a, b) for a in NAMES for b in NAMES}
assert sum(v == "cloud" for v in GRID.values()) == 2 and sum(v == "foam" for v in GRID.values()) == 4


def drop(c, x, y, what):
    c.circle((x, y), 0.62, color="white", width=0.5, fill="#F4F6F8" if what == "cloud" else DROP)
    if what == "foam":
        for dx, dy, r in ((-0.25, 0.1, 0.14), (0.12, 0.28, 0.11), (0.2, -0.08, 0.17), (-0.1, -0.3, 0.12), (0.38, 0.2, 0.08),
                          (-0.38, -0.18, 0.08), (0.18, -0.4, 0.08)):
            c.circle((x + dx, y + dy), r, color="white", width=0.5, fill=tint(DROP, 0.55))
    if what == "clear":
        c.arc((x, y), 0.42, 110, 165, color="white", width=0.8)


@figure("p2-02-mixing-grid", size=(FULL, 2.75), kind="drawing",
        alt="A dark plate with four rows and four columns of drops. Rows and columns are Epsom salt, washing soda, "
            "baking soda and citric acid. The two drops of Epsom salt with washing soda are white. The four drops of "
            "citric acid with washing soda or baking soda have bubbles. The other ten are clear.")
def mixing_grid(c):
    w, h = 2.9, 1.65
    c.rounded_rect(0, 0, 4 * w, 4 * h, 0.25, color=None, fill=PLATE)
    for i, a in enumerate(NAMES):
        c.label(((i + 0.5) * w, 4 * h + 0.45), f"\\text{{\\strut {a}}}", pos="center")
        c.text((-0.3, (3.5 - i) * h), a, pos="left", gap=0)
        for j, b in enumerate(NAMES):
            drop(c, (j + 0.5) * w, (3.5 - i) * h, GRID[a, b])
    for y, what, words in ((5.3, "clear", "stays clear"), (3.3, "cloud", "turns white"), (1.3, "foam", "makes bubbles")):
        c.rounded_rect(12.4, y - 0.8, 14.0, y + 0.8, 0.2, color=None, fill=PLATE)
        drop(c, 13.2, y, what)
        c.text((14.3, y), words, pos="right", gap=0)
