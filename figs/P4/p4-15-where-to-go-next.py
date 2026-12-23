"""P4, Chapter 15, fig:clo-where-next. Six planned volumes that go on from the last chapter."""

from _p4_15 import FULL, HIDDEN, NEW, card, page, tint

from chb.figlib import figure


@figure("p4-15-where-to-go-next",
        size=(FULL, 2.7),
        aspect="auto",
        kind="map",
        alt="A box in the middle, rates and steps, with six arrows to six volumes. P7 Electrochemistry: a voltage turns the rate. "
        "P9 Photochemistry: a molecule with a clock of its own. P14 Chemical Reaction Dynamics: one collision at a time. P17 "
        "Reaction Networks: a hundred steps, and chance. I7 Inorganic Reaction Mechanisms: a metal ion swaps partners. B6 "
        "Enzymes: a helper with a pocket.")
def where_to_go_next(c):
    page(c, FULL, 2.7)
    card(c, 5.35, 2.7, 8.1, 4.15, NEW, tint(NEW, 0.85), width=1.0)
    c.text((6.73, 3.68), "rates and steps", pos="center", color=NEW)
    c.text((6.73, 3.15), "(P4)", pos="center", color=NEW)
    rows = (
        (
            0.1,
            (
                ("P7", "Electrochemistry", "a voltage turns the rate"),
                ("P9", "Photochemistry", "a clock in one molecule"),
                ("P14", "Reaction Dynamics", "one collision at a time"),
            ),
        ),
        (
            8.86,
            (
                ("P17", "Reaction Networks", "a hundred steps, chance"),
                ("I7", "Inorganic Mechanisms", "a metal swaps partners"),
                ("B6", "Enzymes", "a helper with a pocket"),
            ),
        ),
    )
    for x, items in rows:
        for i, (code, name, words) in enumerate(items):
            y = 4.95 - 2.3 * i
            card(c, x, y, x + 4.5, y + 1.55, "muted", "white")
            c.text((x + 0.25, y + 1.08), code, pos="right", gap=0, color=HIDDEN)
            c.text((x + 1.1, y + 1.08), name, pos="right", gap=0, color=HIDDEN)
            c.text((x + 0.25, y + 0.45), words, pos="right", gap=0)
            left = x < 5
            px, qx = (5.3, x + 4.55) if left else (8.15, x - 0.05)
            c.path([(px, 3.9 - 0.47 * i), (qx, y + 0.78)], color="muted", width=1.1, arrow="->")
