"""P4, Chapter 15, fig:clo-second-mechanism. The fork, the fork with one more stop, and the door."""

from _p4_15 import FORMED, FULL, HIDDEN, HOI, IOD, IOD2, NEW, OLD, PER, card, page, pill

from chb.figlib import figure


@figure("p4-15-second-mechanism",
        size=(FULL, 2.75),
        aspect="auto",
        kind="mechanism",
        alt="Three lists of steps. Upper, the fork: iodide and peroxide give HOI; HOI goes on to iodine or back to iodide. Middle: "
        "the same with one more stop, Y, between HOI and iodine. These two give the same law. Lower, the door: iodide and "
        "peroxide give HOI and hydroxide in a step that goes both ways; then HOI goes on to iodine. Its law is another one.")
def second_mechanism(c):
    page(c, FULL, 2.75)
    for y, name, words, stop, door in (
        (5.25, "the fork", "same law", False, False),
        (2.95, "one more stop", "same law", True, False),
        (0.65, "a door", "another law", False, True),
    ):
        col = OLD if door else NEW
        card(c, 0.1, y - 0.5, 13.36, y + 1.6, "light", "white")
        c.text((0.35, y + 1.25), name, pos="right", gap=0, color="muted")
        c.text((13.1, y + 1.25), words, pos="left", gap=0, color=col)
        c.label((1.5, y + 0.3), IOD + " + " + PER, pos="center")
        pill(c, 5.0, y + 0.3, HOI, HIDDEN, 1.3)
        if door:
            c.path([(2.75, y + 0.42), (4.25, y + 0.42)], width=1.2, arrow="->")
            c.path([(4.25, y + 0.18), (2.75, y + 0.18)], width=1.2, arrow="->", color=OLD)
            c.label((3.5, y - 0.15), "\\text{with }\\mathrm{OH^-}", pos="center", color=OLD)
        else:
            c.path([(2.75, y + 0.3), (4.25, y + 0.3)], width=1.2, arrow="->")
            c.path([(5.0, y - 0.03), (4.85, y - 0.27), (4.4, y - 0.27), (3.2, y - 0.27)], width=1.2, arrow="->", color=OLD)
            c.label((5.2, y - 0.2), "+" + PER, pos="right", gap=0, color=OLD)
        end = 9.0 if not stop else 8.4
        c.path([(5.75, y + 0.3), (end - 0.6, y + 0.3)], width=1.2, arrow="->", color=NEW)
        c.label(((5.15 + end) / 2, y + 0.62), "+" + IOD, pos="center", color=NEW)
        if stop:
            pill(c, 8.4, y + 0.3, "\\mathrm{Y}", HIDDEN, 1.0)
            c.path([(9.0, y + 0.3), (10.7, y + 0.3)], width=1.2, arrow="->", color=NEW)
            pill(c, 11.4, y + 0.3, IOD2, FORMED, 1.1)
        else:
            pill(c, 9.1, y + 0.3, IOD2, FORMED, 1.1)
