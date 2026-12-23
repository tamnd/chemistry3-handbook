"""S15, Chapter 4, fig:kar-wrong-number-runs-on. The choice for water gives the number of calcium, and so its place beside potassium."""

from _s15 import GREY, MARK, box, link, page

from chb.figlib import FULL, figure

RATIO = 40.1 / 16.0                                # g of calcium for 1 g of oxygen in quicklime
CA = [RATIO * o for o in (8, 16)]
assert [round(x) for x in CA] == [20, 40]


@figure("s15-04-wrong-number-runs-on", size=(FULL, 2.9), kind="drawing",
        alt="Two columns of boxes under each other, joined by arrows. Left: water is HO, so O = 8, so calcium is 20, so in the list 20 is far from potassium, 39. Right: water is H2O, so O = 16, so calcium is 40, so in the list 39 and 40 are neighbours. "
            "Between them stand the two weighings, which are the same for both: 8 g of oxygen for 1 g of hydrogen, and 40.1 g of calcium for 16.0 g of oxygen.")
def runs_on(c):
    page(c, FULL, 2.9)
    y = (6.75, 4.95, 3.15, 0.95)
    for x, col, first, o, ca, last in ((2.4, GREY, "HO", 8, 20, ["calcium 20 is far from", "potassium 39"]), (11.06, MARK, "H_2O", 16, 40, ["calcium 40 is next to", "potassium 39"])):
        a = box(c, x, y[0], 3.0, 0.9, rf"\mathrm{{water\ is\ {first}}}", colour=col, math_label=True)
        b = box(c, x, y[1], 3.0, 0.9, f"O = {o}", colour=col)
        d = box(c, x, y[2], 3.0, 0.9, f"Ca = {ca}", colour=col)
        e = box(c, x, y[3], 4.4, 1.35, last, colour=col, strong=True)
        for p, q in ((a, b), (b, d), (d, e)):
            link(c, p, q, colour=col)
    for v, lines in ((5.85, ["weighed: 8 g of oxygen", "for 1 g of hydrogen"]), (4.05, ["weighed: 40.1 g of calcium", "for 16.0 g of oxygen"])):
        for k, t in enumerate(lines):
            c.text((6.73, v + 0.21 - 0.42 * k), t)
        c.arrow((4.6, v), (2.65, v), color="muted", width=0.7)
        c.arrow((8.86, v), (10.81, v), color="muted", width=0.7)
