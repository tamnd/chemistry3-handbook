"""I2, Chapter 3, fig:cis-axis. The rule for the two hands: look along the axis, start at the near atom, go to the far one."""

from _i2_03 import LEFT, RIGHTHAND, page, panel, seen

from chb.figlib import FULL, figure


@figure("i2-03-along-the-axis", size=(FULL, 2.75), aspect="auto", kind="molecule-3d",
        alt="Two propellers seen along the axis. Three strong nitrogen discs are near and three pale ones are far. In the left propeller the blades "
            "run from near to far against the clock, and its letter is lambda. In the right one they run with the clock, and its letter is delta.")
def along_the_axis(c):
    page(c, FULL, 2.75)
    for k, (turn, word, words, hue) in enumerate(((60, "Λ", "against the clock", LEFT), (-60, "Δ", "with the clock", RIGHTHAND))):
        x = 3.4 + 6.66 * k
        panel(c, x - 3.27, 0.1, x + 3.27, 6.9)
        seen(c, (x, 3.85), 1.85, turn)
        c.text((x, 1.0), rf"\strut\textbf{{{word}}}", gap=0, color=hue)
        c.text((x, 0.5), r"\strut near to far: " + words, gap=0)
        c.text((x - 3.1, 6.5), r"\strut strong: near", pos="right", gap=0, color="mutedtext", size="footnotesize")
        c.text((x + 3.1, 6.5), r"\strut pale: far", pos="left", gap=0, color="mutedtext", size="footnotesize")
