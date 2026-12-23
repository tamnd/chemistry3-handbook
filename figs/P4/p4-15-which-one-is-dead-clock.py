"""P4, Chapter 15, fig:clo-which-dead. Three lists and the record that they must pass."""

from _p4_15 import FORMED, FULL, GREY, HOI, NEW, OLD, PER, USED, card, page, tint

from chb.figlib import figure


@figure("p4-15-which-one-is-dead-clock",
        size=(FULL, 2.2),
        aspect="auto",
        kind="drawing",
        alt="Three cards on the left: no fork, HOI goes forward only; the fork, back with peroxide; the door, back with hydroxide. "
        "On the right the record, invented: with half the peroxide the wait is 1.5 times as long, with half the iodide 3.0 "
        "times.")
def which_one_is_dead_clock(c):
    page(c, FULL, 2.2)
    for i, (name, words, col) in enumerate(
        (
            ("no fork", "$" + HOI + "$ goes forward only", GREY),
            ("the fork", "back with $" + PER + "$", NEW),
            ("the door", "back with $\\mathrm{OH^-}$", OLD),
        )
    ):
        y = 3.75 - 1.72 * i
        card(c, 0.15, y, 6.3, y + 1.45, col, tint(col, 0.94))
        c.text((0.5, y + 1.0), name, pos="right", gap=0, color=col)
        c.text((0.5, y + 0.45), words, pos="right", gap=0)
        c.path([(6.45, y + 0.72), (7.45, y + 0.72)], color="muted", width=1.0, arrow="->")
    card(c, 7.65, 0.31, 13.3, 5.2, "muted", "white")
    c.text((10.48, 4.75), "the record (invented)", pos="center", color="muted")
    for y, words, n, col in ((3.35, "half the peroxide", 1.5, USED), (1.55, "half the iodide", 3.0, FORMED)):
        c.text((8.0, y + 0.65), words, pos="right", gap=0, color=col)
        for k, v in ((0, 1.0), (1, n)):
            c.path(
                [(8.0, y - 0.45 * k), (8.0 + 1.3 * v, y - 0.45 * k), (8.0 + 1.3 * v, y + 0.32 - 0.45 * k), (8.0, y + 0.32 - 0.45 * k)],
                closed=True,
                color=col,
                width=0.8,
                fill="white" if k else tint(col, 0.8),
                dash="dashed" if k else "solid",
            )
            c.text((8.1 + 1.3 * v, y + 0.16 - 0.45 * k), f"{v:.1f}", pos="right", gap=2)
