"""P4, Chapter 14, fig:osc-in-words. The round of the model of Field and Noyes in four cards."""

from _p4_14 import BRAKE, FORMED, FULL, HIDDEN, card, lines, page, tint

from chb.figlib import figure

FOUR = ((0.2, 4.2, "1  the brake is on", ("The helper is held", "at a trace."), BRAKE), (7.4, 4.2, "2  the brake runs down", ("The signal fades, and", "the brake with it."), BRAKE),
        (7.4, 0.4, "3  all at once", ("The helper makes more", "of itself, and it soars."), HIDDEN), (0.2, 0.4, "4  the signal answers", ("It rises late, and it", "makes a new brake."), FORMED))


@figure("p4-14-three-areas-of-the-model", size=(FULL, 2.7), kind="drawing",
        alt="Four cards in a ring with arrows from one to the next. 1, the brake is on: the helper is held at a trace. 2, the brake runs down: the "
            "signal fades and the brake with it. 3, all at once: the helper makes more of itself and soars. 4, the signal answers: it rises late and "
            "makes a new brake. Then the ring starts again.")
def ring(c):
    page(c, FULL, 2.7)
    for x, y, name, words, colour in FOUR:
        card(c, x, y, x + 5.8, y + 2.3, colour, tint(colour, 0.94))
        c.text((x + 0.3, y + 1.85), name, pos="right", gap=0, color=colour)
        lines(c, x + 0.3, y + 1.15, *words, step=0.5)
    for a, b in (((6.15, 5.35), (7.25, 5.35)), ((10.3, 4.05), (10.3, 2.85)), ((7.25, 1.55), (6.15, 1.55)), ((3.1, 2.85), (3.1, 4.05))):
        c.path([a, b], width=1.6, color="muted", arrow="->")
