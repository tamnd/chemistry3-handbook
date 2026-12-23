"""P4, Chapter 2, fig:fad-error-coefficient-is-order. One reaction written in two ways, two readings, and one straight line."""

from _p4_02 import BACK, FULL, USED, card, frame, page

from chb.figlib import figure


@figure("p4-02-error-coefficient-is-order", size=(FULL, 2.2), kind="story",
        alt="Two sheets of paper. On the first stands the equation with 2 N2O5, and below it the guess: order 2. On the second stands the equation with one "
            "N2O5, and below it the guess: order 1. On the right the logarithm of the pressure against the time is one straight line, with the words: "
            "order 1, on both sheets.")
def papers(c):
    page(c, FULL, 2.2)
    for y, eq, said in ((3.15, "\\mathrm{2\\,N_2O_5 \\rightarrow 4\\,NO_2 + O_2}", "“2 in front, so order 2”"),
                        (0.45, "\\mathrm{N_2O_5 \\rightarrow 2\\,NO_2 + \\tfrac{1}{2}\\,O_2}", "“1 in front, so order 1”")):
        card(c, 0.25, y, 5.6, y + 2.15, fill="#FBFAF5")
        c.label((2.92, y + 1.45), eq, pos="center")
        c.text((2.92, y + 0.55), said, pos="center", color=BACK)
    c.arrow((5.8, 4.2), (7.1, 3.5), color="muted", width=0.9)
    c.arrow((5.8, 1.6), (7.1, 2.3), color="muted", width=0.9)
    f = frame(c, (0, 1), (0, 1), (8.0, 0.85, 12.3, 4.3))
    f.axes("t", "\\ln p", xticks=(), yticks=(), over=0.2)
    c.segment(f(0, 0.93), f(1, 0.1), color=USED, width=1.7)
    c.text((10.3, 5.1), "the flask: order 1", pos="center", color=USED)
