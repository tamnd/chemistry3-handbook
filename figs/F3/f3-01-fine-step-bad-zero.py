"""F3, Chapter 1, fig:val-fine-step-bad-zero. One coin on a coarse scale with a good zero and on a fine scale with a bad one."""

from _f3_01 import COIN, LATER, MEAN, READ, display, tint

from chb.figlib import WIDE, figure

ZERO = 3.01                                            # g, the wrong zero of the second scale
FINE = round(COIN + ZERO, 2)
assert f"{FINE:.2f}" == "10.53" and f"{FINE - COIN:.2f}" == "3.01" and f"{round(COIN) - COIN:.2f}" == "0.48"


@figure("f3-01-fine-step-bad-zero", size=(WIDE, 2.0), kind="graph",
        alt="Two lines from 7 to 11 grams, each with the coin at 7.52 grams. On the upper line the display 8 g stands close to the coin, "
            "with a wide block from 7.5 to 8.5. On the lower line the display 10.53 g stands far to the right, as a thin stroke.")
def fine_step_bad_zero(c):
    def x(m):
        return 4.2 * (m - 7)

    for y, shown, half, words, colour, error in ((4.6, round(COIN), 0.5, "8 g", READ, "error +0.48 g"),
                                                 (0, FINE, 0.005, "10.53 g", LATER, "error +3.01 g")):
        c.segment((x(6.9), y), (x(11.1), y), width=0.9)
        for m in range(7, 12):
            c.segment((x(m), y), (x(m), y - 0.2), width=0.7)
            c.text((x(m), y - 0.62), f"{m} g", pos="center")
        c.polygon([(x(shown - half), y), (x(shown + half), y), (x(shown + half), y + 0.75), (x(shown - half), y + 0.75)], color=colour,
                  width=0.8, fill=tint(colour, 0.65))
        c.segment((x(COIN), y), (x(COIN), y + 1.9), color=MEAN, width=1.6)
        c.arrow((x(COIN), y + 1.35), (x(shown), y + 1.35), color=MEAN, width=1.0)
        c.text((x(COIN) - 0.2, y + 1.6), "coin", pos="left", color=MEAN, gap=0)
        display(c, x(shown) + (3.4 if y else 0), y + (1.35 if y else 2.3), words, w=2.2, h=0.95, colour=colour)
        c.text((x(9.0) if not y else x(COIN) + 0.1, y + (1.75 if not y else 1.95)), error, pos="right" if y else "center", color=MEAN, gap=0)
