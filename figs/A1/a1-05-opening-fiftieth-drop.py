"""A1, Chapter 5, fig:abt-opening. Two flasks with litmus after 49 and after 50 drops, in the real colours."""

from _a1_05 import STRUT, burette, drop, flask, page

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them
RED, BLUE = "#D2454F", "#3F63B0"
assert round(25 * 0.0099 / 0.1 / 0.05, 1) == 49.5


@figure("a1-05-opening-fiftieth-drop", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Two pictures of the same flask under a burette. After drop 49 the liquid is red. One more drop falls, and after drop 50 the whole liquid is blue.")
def opening(c):
    page(c, FULL, 2.7)
    for x, n, colour in ((3.3, 49, RED), (10.1, 50, BLUE)):
        c.segment((x - 2.3, 0.95), (x + 2.3, 0.95), color="#8A8F98", width=2.0)
        flask(c, x, 1.0, 3.0, colour, 0.36)
        burette(c, x, 4.05, 2.6, 0.62)
        c.text((x, 0.42), STRUT + f"after drop {n}")
    drop(c, 3.3, 3.72, 0.085)
    c.arrow((5.65, 2.3), (7.75, 2.3), width=1.4)
    c.text((6.7, 2.65), STRUT + "one drop more")
