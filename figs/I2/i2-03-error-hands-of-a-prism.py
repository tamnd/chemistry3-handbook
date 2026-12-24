"""I2, Chapter 3, fig:cis-prism-error. The turn between the two triangles: none, half way, and full."""

from _i2_03 import page, panel, seen

from chb.figlib import FULL, figure


@figure("i2-03-error-hands-of-a-prism", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="Three propellers seen along the axis. On the left the far triangle lies under the near one, the blades are straight, and there is no hand. In the "
            "middle the far triangle is turned by 30 degrees, and on the right by 60 degrees. Both have a hand.")
def error_hands_of_a_prism(c):
    page(c, FULL, 2.3)
    for k, (turn, word) in enumerate(((0, "no hand"), (30, "a hand"), (60, "a hand"))):
        x = 2.3 + 4.43 * k
        panel(c, x - 2.12, 0.1, x + 2.12, 5.75)
        seen(c, (x, 3.3), 1.55, turn, far=0.62 if turn == 0 else 1.0, r=0.24, colour="#1D4ED8" if turn else "#475569", out=0.42 if turn > 30 else 0.3)
        c.text((x, 0.98), rf"\strut turned by {turn} degrees" if turn else r"\strut a straight prism", gap=0)
        c.text((x, 0.48), r"\strut " + word, gap=0, color="mutedtext")
