"""T1, Chapter 1. An evaporator in three views: the vessel, the box, the table."""

from _t1 import ENERGY, GREY, SUGAR, page, tint, words
from _t1_flowsheet import Sheet, Streams
from _t1_numbers import JUICE, STEAM_OFF, SYRUP

from chb.figlib import FILL, FULL, MARK, figure

H = 2.75


@figure("t1-01-three-views-evaporator", size=(FULL, H), kind="three-views",
        alt="Three views of an evaporator. What you see: a tall closed vessel with juice that boils in it, heated from below, with a pipe for steam at the top. The box: juice goes in, steam and syrup come out, and heat comes in. The table: sugar 150.0, 0 and 150.0 kg, water 850.0, 769.2 and 80.8 kg.")
def way(c):
    page(c, FULL, H)
    data = Streams({1: JUICE, 2: STEAM_OFF, 3: SYRUP}).close([1], [2, 3])
    for x, t in ((1.9, "What you see"), (6.2, "The box"), (11.4, "The table, in kg")):
        words(c, x, 6.6, t)
    # the vessel
    c.path([(1.0, 1.5), (2.8, 1.5), (2.8, 3.1), (1.0, 3.1)], closed=True, color=None, fill=tint(SUGAR, 0.75), layer=FILL)
    c.path([(1.0, 1.5), (1.0, 4.6), (1.65, 5.1), (1.65, 5.9)], width=1.2)
    c.path([(2.15, 5.9), (2.15, 5.1), (2.8, 4.6), (2.8, 1.5)], width=1.2)
    c.path([(1.0, 1.5), (1.6, 1.05), (1.6, 0.6)], width=1.2)
    c.path([(2.2, 0.6), (2.2, 1.05), (2.8, 1.5)], width=1.2)
    for k in range(5):
        x = 1.2 + 0.35 * k
        c.path([(x, 1.6), (x, 2.75)], color=ENERGY, width=1.6)
    for x, y in ((1.35, 2.95), (1.75, 3.25), (2.1, 2.95), (2.5, 3.3), (1.55, 3.55), (2.25, 3.65)):
        c.circle((x, y), 0.07, color=GREY, width=0.6, layer=MARK)
    c.arrow((0.2, 3.4), (0.95, 3.4), width=1.1)
    c.arrow((1.9, 5.3), (1.9, 6.15), width=1.1)
    c.arrow((1.9, 0.95), (1.9, 0.25), width=1.1)
    # the box
    s = Sheet(c)
    s.unit("pan", 6.2, 3.4, ["boil", "down"], w=1.6, h=1.3)
    s.go(1, (4.3, 3.4), "pan", "juice", where=(4.75, 3.95, "center"))
    s.go(2, "pan", (6.2, 5.5), "steam", out="top", kind="gone", where=(6.45, 5.3, "right"))
    s.go(3, "pan", (8.1, 3.4), "syrup", where=(7.7, 3.95, "center"))
    s.go(None, (6.2, 1.5), "pan", into="bottom", kind="energy")
    words(c, 6.45, 1.7, "heat", pos="right", colour=ENERGY)
    # the table
    data.table(c, (9.85, 4.6), ["sugar", "water"], digits=1, height=0.6, blank="0", widths=[1.25, 1.1, 1.1])
