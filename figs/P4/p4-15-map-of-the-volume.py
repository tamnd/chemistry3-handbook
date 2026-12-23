"""P4, Chapter 15, fig:clo-map. The way from a signal to a mechanism, as a ring with the chapters."""

from _p4_15 import FORMED, FULL, HIDDEN, NEW, USED, card, lines, page, tint

from chb.figlib import figure


@figure("p4-15-map-of-the-volume",
        size=(FULL, 3.0),
        aspect="auto",
        kind="map",
        alt="A ring of six boxes with arrows. A signal, Chapter 1; an amount and an order, Chapter 2; a constant with an error, "
        "Chapter 3; lists of steps, Chapters 4, 6, 10 and 14; barriers and meetings, Chapters 5, 7 and 8; the lists that are "
        "left. From the last one an arrow named a new forecast leads back to the signal. In the middle four questions: "
        "pressure, Chapter 9; helpers, Chapter 11; the crowd, Chapter 12; the fastest, Chapter 13.")
def map_of_the_volume(c):
    page(c, FULL, 3.0)
    boxes = (
        ((2.2, 6.2), "a signal", "Chapter 1", USED),
        ((6.73, 6.2), "an order", "Chapter 2", USED),
        ((11.26, 6.2), "an honest constant", "Chapter 3", USED),
        ((11.26, 1.0), "lists of steps", "Chapters 4, 6, 10, 14", HIDDEN),
        ((6.73, 1.0), "barriers, meetings", "Chapters 5, 7, 8", FORMED),
        ((2.2, 1.0), "the list that is left", "Chapter 15", NEW),
    )
    for (x, y), a, b, col in boxes:
        card(c, x - 1.95, y - 0.65, x + 1.95, y + 0.65, col, tint(col, 0.92), width=0.9)
        c.text((x, y + 0.27), a, pos="center", color=col)
        c.text((x, y - 0.27), b, pos="center")
    for p, q in (
        ((4.2, 6.2), (4.73, 6.2)),
        ((8.73, 6.2), (9.26, 6.2)),
        ((11.26, 5.45), (11.26, 1.75)),
        ((9.26, 1.0), (8.73, 1.0)),
        ((4.73, 1.0), (4.2, 1.0)),
        ((2.2, 1.75), (2.2, 5.45)),
    ):
        c.path([p, q], color="muted", width=1.6, arrow="->")
    lines(c, 2.35, 3.9, "a forecast", "asks for a", "new signal", color=NEW, step=0.5)
    lines(c, 11.1, 3.65, "which list", "gives it?", color=HIDDEN, step=0.5, pos="left")
    card(c, 4.65, 2.15, 9.1, 5.05, "light", "white")
    lines(
        c,
        4.9,
        4.6,
        "What does it do with",
        "less pressure? (9)",
        "a helper? (11)",
        "a crowd around? (12)",
        "no time to mix? (13)",
        step=0.52,
    )
