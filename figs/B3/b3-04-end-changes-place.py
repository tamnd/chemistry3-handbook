"""B3, Chapter 4, fig:rpl-end-changes-place. The end of the new strand in the place that adds and in the place that cuts, 30 angstroms apart (1KLN, Beese 1993). A drawing, not a measured shape."""

from _b3 import RIGHT, WRONG, page, tint
from _b3_01 import scissors, words
from _b3_04 import HOLD, NEW, OLD, teeth
from chb.figlib import FULL, figure


@figure("b3-04-end-changes-place", size=(FULL, 2.7), aspect="auto", kind="mechanism",
        alt="Two drawings of the same enzyme with two hollows. On the left the end of the pale new strand lies on the dark template and reaches into the hollow that adds. On the right the last letters have come off the template, and the end lies in the lower hollow, beside scissors.")
def end_changes_place(c):
    page(c, FULL, 2.7)
    for k in range(2):
        x = 0.1 + 6.85 * k
        body = [(x + 2.3, 5.9), (x + 5.4, 6.3), (x + 6.35, 4.9), (x + 5.9, 1.6), (x + 4.1, 0.75), (x + 2.6, 1.5), (x + 2.9, 3.2), (x + 2.0, 4.4)]
        c.path([*body, body[0]], closed=True, smooth=True, fill=tint(HOLD, 0.85), color=HOLD, width=1.4)
        add, cut = (x + 4.45, 4.55), (x + 4.45, 1.95)
        for (u, v), ink in ((add, RIGHT), (cut, WRONG)):
            c.circle((u, v), 0.62, fill="white", color=ink, width=1.5)
        words(c, add[0] + 0.72, add[1] - 0.45, "adds", "right", RIGHT)
        words(c, cut[0] + 0.72, cut[1], "cuts", "right", WRONG)
        y = 5.05
        c.segment((x + 0.1, y), (x + 6.1, y), color=OLD, width=3.6)
        if k == 0:
            teeth(c, x + 0.1, x + 4.35, y - 0.05, y - 0.45)
            c.segment((x + 0.1, y - 0.5), (x + 4.45, y - 0.5), color=NEW, width=3.6)
            c.circle((add[0], y - 0.5), 0.13, fill=NEW, color="#3F63B5", width=0.8)
            c.arrow((add[0], 3.75), (add[0], 2.75), color="ink", width=0.9, both=True)
            words(c, add[0] - 0.15, 3.25, "30 Å", "left")
        else:
            teeth(c, x + 0.1, x + 3.0, y - 0.05, y - 0.45)
            c.path([(x + 0.1, y - 0.5), (x + 1.6, y - 0.5), (x + 3.0, y - 0.55), (x + 3.7, y - 1.3), (x + 3.95, y - 2.3), (x + 4.4, y - 3.05)], color=NEW, width=3.6, smooth=True)
            c.circle((x + 4.4, y - 3.05), 0.13, fill="#E0705A", color=WRONG, width=0.9)
            scissors(c, x + 4.5, y - 2.85, 0.45, 215, WRONG)
        words(c, x + 1.0, y + 0.35, "template")
        words(c, x + 1.1, y - 0.95, "new strand")
        words(c, x + 3.4, 0.3, ("the end goes on", "the end is cut")[k])
