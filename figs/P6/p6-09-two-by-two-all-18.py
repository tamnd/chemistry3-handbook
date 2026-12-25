"""P6, Chapter 9, fig:lef-eighteen. All 18 good settings of the sheet with two rows of two molecules, in four groups."""

from _p6_09 import (
    FULL,
    MANY,
    SHEETS,
    SMALL,
    STORE,
    WAY,
    all_sheets,
    draw_sheet,
    page,
    rect,
    words,
)
from chb.figlib import figure


def group(sheet):
    """The number of upright arrows that point up in a layer, and if two single ones stand on the same side."""
    down = sheet[1]
    ups = [[not v for v in row] for row in down]
    n = [sum(row) for row in ups]
    assert n[0] == n[1]
    return ("none" if n[0] == 0 else "two" if n[0] == 2 else "same" if ups[0] == ups[1] else "different")


@figure("p6-09-two-by-two-all-18", size=(FULL, 3.0), kind="drawing",
        alt="Eighteen small sheets with two rows of two points and eight arrows. First row: four sheets with no arrow up and four with all "
            "upright arrows up. Second row: eight sheets with one arrow up in each layer, on the same side. Third row: two sheets with the "
            "arrow up on different sides.")
def f(c):
    page(c, FULL, 3.0)
    lots = {k: [] for k in ("none", "two", "same", "different")}
    for s in all_sheets(2, 2):
        lots[group(s)].append(s)
    assert [len(v) for v in lots.values()] == [4, 4, 8, 2] and sum(len(v) for v in lots.values()) == SHEETS[4]
    a, w = 0.72, 1.62
    for key, x0, y, s in (("none", 0.25, 6.35, "none up: 4"), ("two", 0.35 + 4 * w, 6.35, "two up: 4"),
                          ("same", 0.3, 3.85, "one up, on the same side: 8"), ("different", 0.3, 1.35, "one up, on different sides: 2")):
        n = len(lots[key])
        for i, (right, down) in enumerate(lots[key]):
            draw_sheet(c, x0 + 0.45 + w * i, y, right, down, a, stub=0.55, r=0.055, color=WAY, up=MANY, width=1.0)
        rect(c, x0 - 0.03, y - 1.22, x0 + w * n - 0.03, y + 0.5, color=STORE, width=0.6)
        words(c, x0 + 0.05, y + 0.78, s, pos="right", color=STORE)
    words(c, 4.2, 1.15, "Brown arrows point up, blue ones point down or to a side.", pos="right", size=SMALL, color=STORE)
    words(c, 4.2, 0.65, "Pale arrows come in again at the opposite edge.", pos="right", size=SMALL, color=STORE)
