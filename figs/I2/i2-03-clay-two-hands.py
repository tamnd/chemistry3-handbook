"""I2, Chapter 3, fig:cis-clay-hands. The two finished models of the lab, seen along a face."""

from _i2_03 import LEFT, RIGHTHAND, clay, page, panel

from chb.figlib import FULL, figure


@figure("i2-03-clay-two-hands", size=(FULL, 2.6), aspect="auto", kind="molecule-3d",
        alt="Two models with a large ball, three strong arms near and three pale arms far. In the left model, lambda, the wires go from near to far against the "
            "clock. In the right one, delta, they go with the clock.")
def clay_two_hands(c):
    page(c, FULL, 2.6)
    for k, (turn, word, words, hue) in enumerate(((60, "Λ", "the first model", LEFT), (-60, "Δ", "the second model", RIGHTHAND))):
        x = 3.4 + 6.66 * k
        panel(c, x - 3.27, 0.1, x + 3.27, 6.5)
        clay(c, (x, 3.75), 2.2, turn)
        c.text((x, 0.95), rf"\strut\textbf{{{word}}}", gap=0, color=hue)
        c.text((x, 0.45), r"\strut " + words, gap=0, color="mutedtext")
