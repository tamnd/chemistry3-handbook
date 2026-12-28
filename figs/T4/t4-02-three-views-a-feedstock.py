"""T4, Chapter 2, fig:fed-three-views-a-feedstock. A tank of naphtha, the chains in it, and the substance that is made from them."""

from _t4_02 import FULL, GREY, arrow, ball, box, figure, page, tank, truck, words


def chain(c, x, y, n, d=0.36):
    pts = [(x + d * i, y + (0.11 if i % 2 else -0.11)) for i in range(n)]
    c.path(pts, color="ink", width=1.0)
    for p in pts:
        ball(c, *p, r=0.11)


@figure("t4-02-three-views-a-feedstock", size=(FULL, 2.7), kind="three-views",
        alt="Three panels. What you see: a round tank with a truck beside it. What is in it: five chains with five to nine carbon atoms. What you write: naphtha gives ethene, C2H4, and other things.")
def views(c):
    page(c, FULL, 2.7)
    for x0, x1, title in ((0.2, 4.4, "what you see"), (4.7, 8.9, "what is in it"), (9.2, 13.4, "what you write")):
        box(c, x0, 0.75, x1, 6.0)
        words(c, (x0 + x1) / 2, 6.4, title)
    tank(c, 1.6, 1.75, 1.1, h=2.2)
    truck(c, 3.0, 1.55, 0.42)
    c.segment((0.4, 1.55), (4.2, 1.55), color=GREY, width=0.8)
    words(c, 2.3, 5.1, "a tank of naphtha")
    for k, n in enumerate((5, 6, 7, 8, 9)):
        chain(c, 6.8 - 0.18 * (n - 1), 4.75 - 0.62 * k, n)
    words(c, 6.8, 1.25, "5 to 9 carbon atoms")
    words(c, 11.3, 4.75, "naphtha")
    arrow(c, [(11.3, 4.4), (11.3, 3.5)])
    c.text((11.3, 3.05), r"$\mathrm{C_2H_4}$", pos="center")
    words(c, 11.3, 2.5, "ethene")
    words(c, 11.3, 1.55, ["with propene, benzene", "and more"], colour="mutedtext")
