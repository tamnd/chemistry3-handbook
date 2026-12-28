"""T4, Chapter 7: a town with a soda works before and after the law of 1863."""

from _t4_07 import arrow, GREY, house, page, panel, SALT_INK, says, tint, tree, words, works

from chb.figlib import FULL, figure

H = 2.6


@figure("t4-07-chimney-and-orchard", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two panels. Before 1863: a works with thick smoke that sinks on houses and bare trees. After: the gas rises through a tower with running water first, little leaves the chimney, the trees have leaves. 95 of 100 parts stay in the water.")
def f(c):
    page(c, FULL, H)
    for x0, head in ((0.2, "before 1863"), (6.85, "after 1863")):
        panel(c, x0, 0.8, x0 + 6.4, 5.7, GREY, 0.975)
        words(c, x0 + 3.2, 6.15, head)
        c.polygon([(x0 + 0.05, 0.85), (x0 + 6.35, 0.85), (x0 + 6.35, 1.4), (x0 + 0.05, 1.4)], fill=tint("#15803D", 0.8), color=None)
    works(c, 0.6, 1.4, 1.2)
    for k, (x, y, r) in enumerate(((2.75, 4.0, 0.2), (3.15, 4.1, 0.28), (3.65, 4.05, 0.33), (4.2, 3.85, 0.36), (4.75, 3.55, 0.36), (5.25, 3.2, 0.34), (5.75, 2.9, 0.3))):
        c.circle((x, y), r, fill=tint(GREY, 0.6), color=GREY, width=0.6)
    for x in (3.6, 5.0, 5.9):
        tree(c, x, 1.4, 0.95, bare=True)
    house(c, 4.0, 1.4, 0.8)
    words(c, 3.5, 5.2, "the gas flies off and comes down again")
    works(c, 7.2, 1.4, 1.2)
    c.rounded_rect(9.55, 1.4, 10.35, 4.1, 0.1, fill=tint(SALT_INK, 0.85), color=SALT_INK, width=1.0)
    for i in range(6):
        for j in range(3):
            c.segment((9.72 + 0.22 * j, 3.8 - 0.4 * i), (9.69 + 0.22 * j, 3.6 - 0.4 * i), color=SALT_INK, width=1.0)
    arrow(c, [(8.95, 2.0), (9.5, 2.0)], colour=GREY)
    arrow(c, [(9.95, 1.35), (9.95, 1.0), (11.0, 1.0)], colour=SALT_INK)
    c.circle((9.95, 4.4), 0.12, fill=tint(GREY, 0.6), color=GREY, width=0.6)
    for x in (10.95, 12.75):
        tree(c, x, 1.4, 0.95)
    house(c, 11.5, 1.4, 0.8)
    tree(c, 12.25, 1.4, 0.7)
    words(c, 11.75, 3.75, ["water runs down,", "gas goes up"], colour=SALT_INK)
    words(c, 10.05, 5.2, "at least 95 of 100 parts stay in the water")
    says(c, 13.3, 0.35, "drawn")
