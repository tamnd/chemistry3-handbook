"""E3, Chapter 12, fig:mbc-check-mould. Two vats, one with a mould at the start and one without."""

from _e3_12 import (
    CELL,
    FULL,
    GREY,
    INK,
    SOY,
    SUGAR,
    arrow,
    cross,
    figure,
    jar,
    page,
    panel,
    smooth,
    tint,
    words,
)


@figure("e3-12-check-leave-out-the-mould", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="Two rows. In the upper row beans and wheat go through a panel with a growing mould and then into a vat with brine. In "
            "the lower row the panel with the mould is crossed out, and the vat has a question mark.")
def check_leave_out_the_mould(c):
    page(c, FULL, 2.6)
    for y, name in ((4.85, "vat A"), (1.75, "vat B")):
        for i, (u, v) in enumerate(((-0.6, -0.2), (-0.15, -0.3), (0.3, -0.2), (-0.4, 0.2), (0.1, 0.2), (0.55, 0.2))):
            c.circle((1.6 + u, y + v), 0.24, fill=tint(SUGAR, 0.6 if i % 2 else 0.3), color=SUGAR, width=1.0)
        words(c, 1.6, y - 0.95, "beans and wheat")
        arrow(c, (2.7, y), (4.0, y))
        panel(c, 4.2, y - 0.75, 7.0, y + 1.1, CELL)
        for u, s in ((-0.7, 0.8), (-0.3, 1.0), (0.1, 1.05), (0.5, 0.95), (0.85, 0.7)):
            c.path(smooth([(5.55 + u, y - 0.55), (5.63 + u, y - 0.55 + 0.6 * s), (5.5 + u, y - 0.55 + 1.2 * s)]), color=CELL, width=1.4)
            c.circle((5.5 + u, y - 0.5 + 1.2 * s), 0.11, fill=CELL, color=CELL, width=0.6)
        words(c, 5.6, y - 1.1, "mould")
        arrow(c, (7.2, y), (9.1, y))
        words(c, 8.1, y + 0.35, "into the brine", color="mutedtext")
        jar(c, 10.4, y - 0.9, 1.9, 2.1, 0.8, tint(SOY, 0.5) if name == "vat A" else tint(GREY, 0.85), lid=False)
        words(c, 11.7, y + 0.2, name, "right")
        words(c, 11.7, y - 0.25, "6 months", "right", "mutedtext")
    cross(c, 5.6, 1.9, 0.75, width=3.0)
    words(c, 10.4, 1.55, "?", color=INK)
