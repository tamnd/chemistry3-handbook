"""P2, Chapter 4, fig:why-lime-loop. Lime goes round between a vessel that takes carbon dioxide and one that gives it back."""

from _p2_04 import LIME, SURR, T_JOHNSTON, ZERO_C, turn

from chb.figlib import FULL, figure, tint

assert 580 + ZERO_C < 700 + ZERO_C < turn(LIME) < T_JOHNSTON < 900 + ZERO_C


@figure("p2-04-lime-loop", size=(FULL * 0.9, 2.3), kind="apparatus",
        alt="Two vessels side by side. The left one, at 580 to 700 degrees, takes in smoke and gives off smoke without most of its "
            "carbon dioxide. Calcium carbonate goes to the right vessel, above 900 degrees, which gives off carbon dioxide. "
            "Calcium oxide goes back to the left.")
def lime_loop(c):
    c.view(-2.9, 14.1, -1.6, 5.7)
    for x, colour, temp, eq in ((0, "accent", "580 to 700 °C", "CaO takes CO₂"), (7.2, SURR, "above 900 °C", "CaCO₃ gives CO₂")):
        c.rounded_rect(x, 0, x + 4.0, 4.0, 0.4, color=colour, fill=tint(colour, 0.85), width=1.1)
        c.text((x + 2.0, 2.55), temp, pos="center")
        c.text((x + 2.0, 1.65), eq, pos="center", color=colour)
    c.arrow((4.15, 3.1), (7.05, 3.1), width=1.6)
    c.text((5.6, 3.5), "CaCO₃", pos="center")
    c.arrow((7.05, 0.9), (4.15, 0.9), width=1.6)
    c.text((5.6, 0.45), "CaO", pos="center")
    c.arrow((-2.2, 1.0), (-0.15, 1.0), color="muted", width=1.6)
    c.text((-1.4, 0.5), "smoke", pos="center", color="muted")
    c.arrow((2.0, 4.15), (2.0, 5.1), color="muted", width=1.6)
    c.text((2.0, 5.4), "cleaner smoke", pos="center", color="muted")
    c.arrow((9.2, 4.15), (9.2, 5.1), color=SURR, width=1.6)
    c.text((9.2, 5.4), "CO₂ to be stored", pos="center", color=SURR)
    c.arrow((9.2, -1.1), (9.2, -0.15), color=SURR, width=1.6)
    c.text((9.4, -0.85), "heat", pos="right", color=SURR)
