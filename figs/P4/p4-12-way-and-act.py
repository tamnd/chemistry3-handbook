"""P4, Chapter 12, fig:cro-way-and-act. The resistances 1/k of the way and of the act in a row, for a slow and a fast act."""

from _p4_12 import ACT, FULL, KD, WAY, bar, lines, page, whole

from chb.figlib import figure

K = 0.92                    # cm for 10^-10 mol s/L


@figure("p4-12-way-and-act", size=(FULL, 2.3), kind="drawing",
        alt="Two rows of bars, drawn to one scale. In the upper row a short teal bar for the way is followed by a violet bar for the act that is seven "
            "times as long. In the lower row the way is as long as before, and the act is only a thin violet strip.")
def bars(c):
    page(c, FULL, 2.3)
    x0 = 1.0
    w = 1e10 / KD
    for y, act, words in ((3.6, 1e9, "a slow act"), (0.95, 1e11, "a fast act")):
        a = 1e10 / act
        assert abs(1e10 / whole(act) - w - a) < 1e-9
        c.text((x0, y + 1.35), words, pos="right", gap=0)
        bar(c, x0, y, x0 + K * w, y + 0.85, WAY)
        bar(c, x0 + K * w, y, x0 + K * (w + a), y + 0.85, ACT)
        c.text((x0 + K * w / 2, y + 0.42), "way", color=WAY)
        if a > 1:
            c.text((x0 + K * (w + a / 2), y + 0.42), "act", color=ACT)
        else:
            c.text((x0 + K * (w + a) + 0.1, y + 0.42), "act", pos="right", gap=0, color=ACT)
        c.brace((x0 + K * (w + a), y - 0.12), (x0, y - 0.12), r"\tfrac{1}{k}")
    lines(c, 6.3, 1.7, "the way is as long as above,", "and it is nearly all there is", pos="right", color="muted")
