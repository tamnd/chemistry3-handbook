"""M1, Chapter 2, fig:gnt-box. Chains that run through many small boxes; one box is outlined."""

from _m1_02 import CHAIN, FULL, GREY, SMALL, bold, figure, page, rect, say, tied

STEP = 1.16


@figure("m1-02-x-rays-see-the-unit", size=(FULL, 2.1), aspect="auto", kind="crystal",
        alt="Four long parallel chains cross a grid of small boxes, two rows with eleven in each. One box is outlined in orange. Each chain goes through all boxes of its row and on beyond both sides of the picture.")
def small_box(c):
    page(c, FULL, 2.1)
    x0, y0, high = 0.35, 1.35, 1.5
    for k in range(12):
        c.segment((x0 + STEP * k, y0), (x0 + STEP * k, y0 + 2 * high), color="#C9CDD3", width=0.9)
    for k in range(3):
        c.segment((x0, y0 + high * k), (x0 + 11 * STEP, y0 + high * k), color="#C9CDD3", width=0.9)
    rect(c, x0 + 5 * STEP, y0 + high, x0 + 6 * STEP, y0 + 2 * high, SMALL, "#FBEFE2", 2.4)
    for k in range(4):
        y = y0 + high * (0.25 + 0.5 * k)
        tied(c, [(0.02 + STEP / 2 * i, y + 0.09 * (-1) ** i) for i in range(24)], 0.12)
    say(c, x0 + 5.5 * STEP, 4.85, bold("the box that repeats"), color=SMALL)
    say(c, 6.73, 0.8, "The chains go on at both sides. The box does not say how far.", color=GREY)
