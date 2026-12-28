"""T4, Chapter 5: the four words of the storage rules"""

from _t4_05 import arrow, figure, FULL, GREY, house, MASS, NITROGEN, page, panel, PHOSPHORUS, rect, RIGHT, SOIL, tint, words

H = 2.15


@figure("t4-05-what-storage-rules-say", size=(FULL, H), kind="drawing",
        alt="Four panels. Apart: a building of its own with one storey. Clean: walls, floors and equipment. Cool: fresh air, and far from heat and fire. Known: the fire service knows that it is there.")
def f(c):
    page(c, FULL, H)
    for k, (head, ink, lines) in enumerate((("apart", MASS, ["its own building,", "one storey high"]), ("clean", RIGHT, ["walls, floors", "and equipment"]), ("cool", NITROGEN, ["fresh air, and far", "from heat and fire"]), ("known", PHOSPHORUS, ["the fire service", "has been told"]))):
        x = 0.3 + 3.35 * k
        panel(c, x, 0.9, x + 3.05, 5.2, ink)
        words(c, x + 1.52, 4.8, head, colour=ink)
        words(c, x + 1.52, 1.65, lines)
    house(c, 1.2, 2.6)
    c.segment((0.6, 2.6), (3.05, 2.6), color=GREY, width=1.0)
    c.segment((4.25, 2.6), (6.1, 2.6), color=RIGHT, width=2.0)
    c.segment((5.0, 2.6), (5.7, 4.1), color=SOIL, width=2.0)
    c.polygon([(4.65, 2.62), (5.25, 2.62), (5.15, 3.0), (4.9, 3.0)], fill=tint(SOIL, 0.4), color=SOIL, width=0.8)
    c.segment((8.0, 2.75), (8.0, 4.2), color=GREY, width=4.2)
    c.segment((8.0, 2.75), (8.0, 3.3), color=NITROGEN, width=2.2)
    c.circle((8.0, 2.75), 0.2, color=NITROGEN, width=1.0, fill=tint(NITROGEN, 0.3))
    for y in (3.1, 3.5, 3.9):
        arrow(c, [(8.5, y), (9.4, y)], colour=NITROGEN, width=1.1)
    rect(c, 11.0, 2.6, 12.9, 4.1, colour=PHOSPHORUS, width=1.1, fill="#ffffff")
    for y in (3.75, 3.4, 3.05):
        c.segment((11.3, y), (12.6, y), color=GREY, width=1.0)
