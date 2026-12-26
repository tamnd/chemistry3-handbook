"""P5, Chapter 4, fig:shk-lab-strips. The first four strips of the ladder at their scale, and the strips on the band."""

from _p5_04 import (
    FULL,
    GREY,
    SHAKE,
    figure,
    page,
    say,
    says,
    tint,
)

H = 3.5
STRIPS = (115, 111, 107, 103)                 # mm, from the text of the lab
BAND = 0.0135                                 # cm of the page for 1 mm in the drawing on the right


@figure("p5-04-lab-steps-of-paper", size=(FULL, H), kind="drawing",
        alt="Left, four strips of paper side by side, 115, 111, 107 and 103 millimetres long. Each one is 4 millimetres shorter than its neighbour. Right, the same strips are glued one above the other on a long band. Their borders are the rungs 0 to 4, at 0, 115, 226, 333 and 436 millimetres. The band goes on.")
def draw(c):
    page(c, FULL, H)
    for k, long in enumerate(STRIPS):
        x, y, top = 0.8 + 1.75 * k, 1.1, 1.1 + 0.052 * long
        c.polygon([(x, y), (x + 1.0, y), (x + 1.0, top), (x, top)], color="ink", width=0.8, fill=tint(SHAKE, 0.55 + 0.1 * k))
        say(c, x + 0.5, (y + top) / 2, f"{k} to {k + 1}", pos="center")
        say(c, x + 0.5, top + 0.3, f"{long}", pos="center", size="normalsize")
        if k:
            c.arrow((x + 0.5 - 0.75, top + 0.052 * 4 + 0.75), (x + 0.5, top + 0.75), color=GREY, width=0.8)
            say(c, x + 0.1, top + 1.12, "4 less", pos="center", color=GREY)
    x, low = 10.2, 1.1
    c.segment((x - 0.25, low), (x - 0.25, 8.0), color=GREY, width=0.8)
    c.segment((x + 1.05, low), (x + 1.05, 8.0), color=GREY, width=0.8)
    height = 0
    for k in range(5):
        y = low + BAND * height
        c.segment((x - 0.25, y), (x + 1.05, y), width=1.4)
        say(c, x + 1.2, y, f"rung {k}" + (f": {height} mm" if k else ""))
        if k < 4:
            top = y + BAND * STRIPS[k]
            c.polygon([(x, y), (x + 0.8, y), (x + 0.8, top), (x, top)], color="ink", width=0.6, fill=tint(SHAKE, 0.55 + 0.1 * k))
            height += STRIPS[k]
    assert height == 436
    say(c, x + 0.4, low + BAND * height + 0.35, "and so on", pos="center", color=GREY)
    says(c, 0.8, 0.45, "drawn, lengths in millimetres", pos="right")
