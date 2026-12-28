"""M3, Chapter 5, fig:idx-four-lines. The job of the pole in four lines, and the one size that is free."""

from _propmap import (
    FULL,
    LOAD,
    METAL,
    RIGHT,
    arrow,
    card,
    figure,
    page,
    pole,
    say,
    tint,
)


@figure("m3-05-what-may-change", size=(FULL, 2.9), kind="drawing",
        alt="Above, a pole on two supports. Its length, its load and its bending are marked as fixed. Below, four round sections from thin to thick with an arrow through them: the thickness is free. "
            "At the right a card with four lines: function, limit, aim, free.")
def free(c):
    page(c, FULL, 2.9)
    pole(c, 0.6, 6.9, 5.2, sag=0.5, thick=0.2, word="load: fixed", push=1.2)
    c.segment((0.6, 5.2), (6.9, 5.2), color="mutedtext", width=0.7, dash="dashed")
    arrow(c, (0.75, 4.1), (6.75, 4.1), "ink", 0.9, both=True)
    say(c, 3.75, 3.78, "length: fixed")
    say(c, 0.4, 6.55, "bending: 10 mm, fixed", pos="right", color="ink")
    for x, r in ((1.1, 0.16), (2.1, 0.28), (3.35, 0.42), (4.95, 0.6)):
        c.circle((x, 2.2), r, color=METAL, width=1.0, fill=tint(METAL, 0.55))
    arrow(c, (0.6, 1.2), (6.0, 1.2), RIGHT, 1.8, both=True)
    say(c, 3.3, 0.7, "thickness: free, so is the material", color=RIGHT)
    card(c, 7.6, 0.5, 13.2, 6.9, r=0.2)
    rows = (("Function", "carry a load in the middle"), ("Limit", "bend by 10 mm at most"), ("Aim", "as light as possible"), ("Free", "the thickness and the material"))
    for k, (a, b) in enumerate(rows):
        y = 6.35 - 1.5 * k
        say(c, 7.85, y, rf"\textbf{{{a}}}", pos="right", color=RIGHT if k == 3 else LOAD if k < 2 else "ink")
        say(c, 7.85, y - 0.5, b, pos="right")
