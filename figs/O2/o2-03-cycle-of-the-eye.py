"""O2, Chapter 3, fig:imi-cycle. The round of retinal in a rod cell. The dyes come from the records retinal and retinal-11-cis."""

from _o2_03 import FILL, FULL, IN, OUT, card, dye, figure, general, lines, move, page, tint, words

H = 3.6
LIGHT, DARK = "#B45309", "ink"
W, T = 5.0, 2.45
ROWS = (7.8, 4.57, 1.34)


def place(c, x, y, bent_form, end, title, fill="white"):
    """One card: the dye with the bond at its end in colour, and what it is."""
    card(c, x - W / 2, y - T / 2, x + W / 2, y + T / 2, "muted", fill)
    d, at = general(c, dye(bent_form, end), x + (0.15 if bent_form else 0), y + (0.1 if bent_form else -0.2), bond=0.36, middle=True)
    c.segment(tuple(at(18)), tuple(at(19)), color=tint(OUT if end == "O" else IN, 0.6), width=10, layer=FILL)
    words(c, x - W / 2 + 0.2, y + (0.3 - T / 2 if bent_form else T / 2 - 0.3), title, "ink", "right")


@figure("o2-03-cycle-of-the-eye", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="A round of five cards. Upper left: bent retinal on lysine as an imine with a proton, 498 nanometres. Light leads to the upper right: the "
            "same with a straight chain. A proton leaves: right in the middle, the imine without its proton, 380 nanometres. Water comes in: lower "
            "right, straight retinal as an aldehyde, and the lysine is free. Other proteins bend it: lower left, the bent aldehyde. The lysine takes "
            "it, water leaves, and the round is closed at the upper left.")
def cycle(c):
    page(c, FULL, H)
    a, b = 0.12 + W / 2, 13.34 - W / 2
    place(c, a, ROWS[0], True, "NH", "bent, on lysine: 498 nm", tint("#C2410C", 0.9))
    place(c, b, ROWS[0], False, "NH", "straight, on lysine")
    place(c, b, ROWS[1], False, "N", "no proton: 380 nm", tint("#EAB308", 0.85))
    place(c, b, ROWS[2], False, "O", "straight, not tied")
    place(c, a, ROWS[2], True, "O", "bent, not tied")
    left, right, m = a + W / 2 + 0.1, b - W / 2 - 0.1, (a + b) / 2
    c.arrow((left, ROWS[0]), (right, ROWS[0]), color=LIGHT, width=2.2)
    words(c, m, ROWS[0] + 0.32, "light", LIGHT)
    for k, t in ((0, "a proton leaves"), (1, "water comes in")):
        c.arrow((b, ROWS[k] - T / 2 - 0.06), (b, ROWS[k + 1] + T / 2 + 0.06), color=DARK, width=1.1)
        words(c, b - 0.25, (ROWS[k] + ROWS[k + 1]) / 2, t, DARK, "left")
    move(c, "A", b + 0.4, (ROWS[1] + ROWS[2]) / 2)
    move(c, "L", b + 0.95, (ROWS[1] + ROWS[2]) / 2)
    c.arrow((right, ROWS[2]), (left, ROWS[2]), color=DARK, width=1.1)
    lines(c, m, ROWS[2] + 1.15, ("other proteins", "bend it again,", "in several steps"), DARK)
    c.arrow((a, ROWS[2] + T / 2 + 0.06), (a, ROWS[0] - T / 2 - 0.06), color=DARK, width=1.1)
    lines(c, a + 0.25, ROWS[1] + 0.35, ("the lysine takes it,", "and water leaves"), DARK, "right")
    move(c, "A", a + 0.5, ROWS[1] - 0.75)
    move(c, "L", a + 1.05, ROWS[1] - 0.75)
