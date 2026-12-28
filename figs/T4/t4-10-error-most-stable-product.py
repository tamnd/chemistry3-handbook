"""T4, Chapter 10, fig:ole-error-most-stable-product. Left the wrong idea, right two hills and a first valley."""

from _t4_10 import ASH, DOWN, FULL, GOOD, GREY, RIGHT, WRONG, arrow, cross, figure, hook, page, says, smooth, words

H = 3.2


@figure("t4-10-error-most-stable-product", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two panels. Left one smooth slope from ethene and oxygen down to carbon dioxide and water. Right a low hill leads to a first valley at minus 105 "
            "kilojoules per mole, the ring, from which an arrow takes the ring out. A higher hill stands before the deep valley at minus 1323.")
def views(c):
    page(c, FULL, H)
    y = lambda v: 5.6 + v * 0.0031                                                           # noqa: E731
    for k, name in enumerate(("the idea", "what happens on silver")):
        x = 0.2 + 5.3 * k
        c.rounded_rect(x, 0.8, x + (5.0 if k == 0 else 7.75), 7.2, 0.12, color=GREY, width=0.8)
        words(c, x + (2.7 if k == 0 else 4.1), 7.6, name)
        (hook if k else cross)(c, x + (1.4 if k == 0 else 1.7), 7.6)
    c.path(smooth([(0.6, y(0)), (1.6, y(0)), (4.0, y(DOWN["ash"])), (4.9, y(DOWN["ash"]))]), color=WRONG, width=2.0)
    words(c, 1.7, y(0) + 0.6, ["ethene", "and oxygen"])
    words(c, 3.55, y(DOWN["ash"]) - 0.33 + 0.0, "all of it here", colour=WRONG)
    x = 5.5
    c.path(smooth([(x + 0.3, y(0)), (x + 1.1, y(0)), (x + 1.9, y(110)), (x + 2.8, y(DOWN["ring"])), (x + 3.8, y(DOWN["ring"])), (x + 4.7, y(270)), (x + 6.2, y(DOWN["ash"])),
                   (x + 7.4, y(DOWN["ash"]))]), color=RIGHT, width=2.0)
    words(c, x + 0.95, y(0) - 0.6, ["ethene", "and oxygen"])
    words(c, x + 3.3, y(DOWN["ring"]) - 0.6, ["the ring", "−105"], colour=GOOD)
    arrow(c, [(x + 3.3, y(DOWN["ring"]) + 0.15), (x + 3.3, 6.45)], colour=GOOD, width=1.8)
    words(c, x + 3.3, 6.72, "taken out", colour=GOOD)
    words(c, x + 5.9, y(270) + 0.15, "higher hill", colour=ASH)
    words(c, x + 7.55, y(DOWN["ash"]) - 0.35, "carbon dioxide and water −1323", pos="left", colour=ASH)
    says(c, 13.2, 0.35, "computed heats in kJ/mol; the hills are drawn by hand")
