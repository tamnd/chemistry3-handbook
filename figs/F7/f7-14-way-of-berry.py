"""F7, Chapter 14, fig:flx-berry. Three moments of the way of Berry: at rest, halfway, and in the next form."""

from _f7_14 import BLUE, ORANGE, five, page

from chb.figlib import FULL, figure


@figure("f7-14-way-of-berry", size=(FULL, 3.0), kind="molecule-3d",
        alt="Three moments of phosphorus pentafluoride with atom 3 toward the reader. At the start 1 and 2 stand above and below in one line, and the angle between 4 and 5 is 120 degrees. Halfway both angles are 150 degrees. At the end the angle between 1 and 2 is 120 degrees, and 4 and 5 stand left and right in one line.")
def way(c):
    page(c, FULL, 3.0)
    for k, (t, over, under, words) in enumerate(((0, 180, 120, "at rest, 12+"), (0.5, 150, 150, "halfway"), (1, 120, 180, "at rest, 45\N{MINUS SIGN}"))):
        x = 2.25 + 4.48 * k
        five(c, (-20, 16, 1.15, (x, 4.7)), t, pivot=True, r=0.3)
        c.text((x, 1.85), words, size="small")
        for y, color, pair, angle in ((1.15, ORANGE, "1 and 2:", over), (0.5, BLUE, "4 and 5:", under)):
            c.circle((x - 1.5, y), 0.15, fill=color, color="ink", width=0.7)
            c.text((x - 1.2, y), pair, size="small", pos="right", gap=0)
            c.label((x + 0.5, y), rf"{angle}^\circ", pos="right", gap=0, size="small")
        if k < 2:
            c.arrow((x + 1.75, 6.1), (x + 2.7, 6.1), width=1.8)
