"""P3, Chapter 8, fig:fug-press-enough. The same squeeze below and above the critical temperature."""

from _p3_08 import HEAT, LIQUID, STEEL, WORK, grey, page, rect, tint, words

from chb.figlib import FULL, figure

W = 0.95 * FULL


@figure("p3-08-misconception-press-enough", size=(W, 2.7), aspect="auto", kind="drawing",
        alt="Two rows of three tubes with a piston that is pushed in from the right. Below the critical temperature the pale gas shrinks, then a dark liquid stands beside the gas with a border, then "
            "all is liquid. Above it the colour of the whole filling grows darker in three steps, and no border appears.")
def press_on(c):
    page(c, W, 2.7)
    pale, middle, dark = tint(LIQUID, 0.85), tint(LIQUID, 0.35), LIQUID
    rows = ((4.35, "below the critical temperature", WORK, ((2.9, 0, pale), (1.7, 0.45, pale), (0.65, 1, pale))),
            (1.25, "above the critical temperature", HEAT, ((2.9, 0, pale), (1.7, 0, middle), (0.65, 0, dark))))
    for y, name, col, stages in rows:
        words(c, 0.3, y + 1.55, name, col, pos="right")
        for k, (length, share, fill) in enumerate(stages):
            x = 0.3 + 4.35 * k
            rect(c, x, y, x + length, y + 1.0, fill, None)
            if share:
                rect(c, x, y, x + length * share, y + 1.0, dark, None)
                if share < 1:
                    c.segment((x + length * share, y), (x + length * share, y + 1.0), color="ink", width=1.4)
            rect(c, x + length, y + 0.02, x + length + 0.22, y + 0.98, STEEL, "ink", 0.7)
            c.path([(x + 3.55, y + 1.0), (x, y + 1.0), (x, y), (x + 3.55, y)], color="ink", width=1.2)
            if k < 2:
                c.arrow((x + 3.7, y + 0.5), (x + 4.2, y + 0.5), color="ink", width=1.3)
    words(c, 0.3 + 4.35 + 0.4, 3.95, "liquid", pos="center")
    words(c, 0.3 + 4.35 + 1.25, 3.95, "gas", pos="center")
    grey(c, W * 1.27, 0.5, "not to scale")
