"""E1, Chapter 13, fig:cla-your-three-packs. The empty form of the lab, with three columns."""

from _e1 import page
from _e1_13 import BACK_SIDE, FRONT, GREY, PLUM, note, quad

from chb.figlib import FILL, FULL, figure, tint

ROWS = (("what is it?", 0.75), ("names in the list", 0.75), ("the line is at name", 0.75), ("eight names, with jobs", 2.0), ("a name after the line", 0.6), ("one claim", 0.8), ("as a question", 1.2))


@figure("e1-13-your-three-packs", size=(FULL, 3.6), kind="graph",
        alt="An empty form with three columns: pack 1, pack 2 and pack 3. The rows are: what is it, names in the list, the line is at name, eight names with jobs, "
            "a name after the line with its grams at most, one claim, as a question. At the foot of each column is a small square: from left to right how likely, from bottom to top what it can do.")
def form(c):
    page(c, FULL, 3.6)
    x0, w, y = 3.7, 3.15, 8.45
    for k, colour in enumerate((FRONT, BACK_SIDE, PLUM)):
        quad(c, x0 + k * w, y, x0 + (k + 1) * w, y + 0.6, color=GREY, width=0.8, fill=tint(colour, 0.7), layer=FILL)
        note(c, x0 + (k + 0.5) * w, y + 0.3, f"pack {k + 1}", "center")
    for name, h in ROWS:
        note(c, x0 - 0.15, y - h / 2, name, "left")
        for k in range(3):
            quad(c, x0 + k * w, y - h, x0 + (k + 1) * w, y, color=GREY, width=0.7)
            if name == "a name after the line":
                note(c, x0 + (k + 1) * w - 0.12, y - h / 2, "at most ....... g", "left", "mutedtext")
        y -= h
    note(c, x0 - 0.15, 1.2, ["up: what it can do", "right: how likely"], "left")
    for k in range(3):
        x = x0 + (k + 0.5) * w
        quad(c, x - 0.62, 0.2, x + 0.62, 1.44, color=GREY, width=0.7)
        c.arrow((x - 0.62, 0.2), (x - 0.62, 1.55), width=0.9)
        c.arrow((x - 0.62, 0.2), (x + 0.75, 0.2), width=0.9)
