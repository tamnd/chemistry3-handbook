"""P2, Chapter 2, fig:sol-opening. Eight glasses: a drop of blue food colour, and one tenth of each glass into the next."""

from _p2_02 import GLASSES, dye_colour, glass, tint

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

W, H, STEP = 1.9, 2.7, 2.75


@figure("p2-02-opening", size=(FULL, 1.75), kind="drawing",
        alt="Eight glasses in a row. A drop of blue food colour falls into the first glass, which is strongly blue. "
            "The second glass is light blue, the third has a trace of blue, and from the fourth glass on the water "
            "looks clear. A curved arrow from each glass to the next is marked one tenth.")
def opening(c):
    for k in range(len(GLASSES)):
        x = k * STEP
        glass(c, x, 0, W, H, 0.72, fill="#" + dye_colour(10.0 ** -k).lstrip("#"))
        c.label((x + W / 2, -0.55), str(k + 1))
        if k:
            a, b = x - STEP + 0.72 * W, x + 0.28 * W
            c.path([(a + (b - a) * t / 12, H + 0.25 + 0.75 * (1 - (t / 6 - 1) ** 2)) for t in range(13)],
                   color="muted", width=0.8, arrow="->")
    c.text((STEP * 1.5 + W / 2 - 0.05, H + 1.5), "one tenth", color="muted")
    # the drop and the tip of the bottle
    x, y = 0.55, H + 0.75
    c.path([(x, y), (x + 0.13, y - 0.28), (x + 0.09, y - 0.42), (x - 0.09, y - 0.42), (x - 0.13, y - 0.28)], closed=True,
           color=None, fill=dye_colour(1))
    c.path([(x - 0.35, y + 1.05), (x - 0.12, y + 0.2), (x + 0.12, y + 0.2), (x + 0.35, y + 1.05)], width=0.9,
           fill=tint("muted", 0.8))
