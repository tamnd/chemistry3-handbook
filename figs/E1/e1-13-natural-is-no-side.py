"""E1, Chapter 13, fig:cla-natural-is-no-side. Where a thing comes from, and what it can do: four corners, each with an example."""

from _e1 import page
from _e1_13 import BACK_SIDE, WARN, note, quad

from chb.figlib import FULL, figure, tint

CORNERS = ((0, 1, ("turpentine", "from the resin of pines")), (1, 1, ("drain cleaner", "from a factory")),
           (0, 0, ("spring water", "from a hill")), (1, 0, ("window glass", "from a factory")))


@figure("e1-13-natural-is-no-side", size=(FULL, 2.4), kind="graph",
        alt="Two axes with four fields. Lower left, from nature and little harm: spring water. Lower right, made and little harm: window glass. Upper left, "
            "from nature and great harm: turpentine. Upper right, made and great harm: drain cleaner.")
def corners(c):
    page(c, FULL, 2.4)
    x0, y0, w, h = 3.2, 1.0, 4.75, 2.35
    for i, j, words in CORNERS:
        colour = WARN if j else BACK_SIDE
        quad(c, x0 + i * w + 0.08, y0 + j * h + 0.08, x0 + (i + 1) * w - 0.08, y0 + (j + 1) * h - 0.08, color=colour, width=0.8, fill=tint(colour, 0.88))
        note(c, x0 + (i + 0.5) * w, y0 + (j + 0.5) * h + 0.24, words[0], "center", colour)
        note(c, x0 + (i + 0.5) * w, y0 + (j + 0.5) * h - 0.24, words[1], "center")
    c.arrow((x0, y0), (x0 + 2 * w + 0.4, y0), width=1.2)
    c.arrow((x0, y0), (x0, y0 + 2 * h + 0.3), width=1.2)
    note(c, x0 + 0.5 * w, 0.5, "from nature", "center")
    note(c, x0 + 1.5 * w, 0.5, "made", "center")
    note(c, x0 - 0.2, y0 + 0.5 * h, "can do little harm", "left")
    note(c, x0 - 0.2, y0 + 1.5 * h, "can do great harm", "left")
