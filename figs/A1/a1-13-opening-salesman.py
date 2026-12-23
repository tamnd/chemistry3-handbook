"""A1, Chapter 13, fig:ubg-opening. The balance with one more digit, its price, and the four doubts of the laboratory."""

from _a1_03 import balance
from _a1_13 import SMALL, SOURCES, STRUT, WRONG, bar, page
from chb.figlib import FULL, figure

H = 2.5


@figure("a1-13-opening-salesman", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A balance with a long display and a price of 1,000 dollars. Beside it are four bars: iodine 0.30, end point 0.60, glass 0.10 and repeats 0.40 percent. "
            "The balance has to do with the shortest bar, the glass.")
def opening(c):
    page(c, FULL, H)
    top = balance(c, 2.7, 1.0, 4.4, "0.51054 g")
    c.path([(0.75, top), (0.75, top + 2.3), (4.65, top + 2.3), (4.65, top)], color="#7C97A6", width=1.0)      # the glass door
    c.polygon([(1.35, 3.0), (3.95, 3.0), (3.95, 3.75), (1.35, 3.75)], fill="#FFFEF7", color=WRONG, width=1.2)
    c.text((2.65, 3.37), STRUT + "1,000 dollars")
    c.text((2.7, 0.45), STRUT + "one more digit", color="mutedtext")
    c.text((6.4, 5.75), STRUT + "one standard uncertainty of each step, in percent", pos="right", size=SMALL, color="mutedtext")
    for k, (name, u, colour) in enumerate(SOURCES):
        y = 4.9 - 1.1 * k
        bar(c, 8.2, y, 6.6 * u, colour, 0.52, f"{u:.2f}", name)
    c.arrow((5.1, 1.55), (6.95, 2.55), color=WRONG, width=1.1, dash="dashed")
    c.text((9.75, 2.7), STRUT + "here the balance would help", pos="right", size=SMALL, color=WRONG)
