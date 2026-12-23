"""P4, Chapter 6, fig:nev-opening. The shelf of the bakery at six times of one day, the 60 pictures as bars, and the book."""

from _p4_06 import CRUST, FULL, WOOD, card, frame, loaf, page, tint

from chb.figlib import figure

SEEN = (("8:10", 0), ("10:00", 1), ("12:00", 1), ("13:20", 2), ("15:00", 0), ("17:10", 1))
COUNT = (22, 22, 11, 4, 1)                             # pictures with 0, 1, 2, 3 and 4 loaves
assert sum(COUNT) == 60 and round(sum(i * n for i, n in enumerate(COUNT)) / 60, 1) == 1.0 and 10 * 3600 / 1000 == 36


@figure("p4-06-opening-empty-shelf", size=(FULL, 2.75), kind="drawing",
        alt="Six small pictures of one shelf with the time below each: empty at 8:10, one loaf at 10:00 and at 12:00, two at 13:20, empty at "
            "15:00, one at 17:10. On the right, bars count 60 pictures: 22 with no loaf, 22 with one, 11 with two, 4 with three, 1 with four. "
            "At the bottom stands the last line of the book of the day: small round loaves sold, 1000.")
def shelf(c):
    page(c, FULL, 2.75)
    for i, (time, n) in enumerate(SEEN):
        x, y = 0.2 + 2.6 * (i % 3), 4.75 - 2.35 * (i // 3)
        card(c, x, y, x + 2.35, y + 1.85, fill=tint(CRUST, 0.93))
        c.path([(x + 0.15, y + 0.3), (x + 2.2, y + 0.3), (x + 2.2, y + 0.45), (x + 0.15, y + 0.45)], closed=True, width=0.7, color=WOOD,
               fill=tint(WOOD, 0.5))
        for k in range(n):
            loaf(c, x + 1.18 + (k - (n - 1) / 2) * 0.98, y + 0.47, 0.43)
        c.text((x + 1.18, y - 0.06), time, pos="below", gap=1, tick=True)
    f = frame(c, (-0.6, 4.6), (0, 26), (9.0, 2.7, 12.6, 6.1))
    f.axes("", "\\text{pictures}", "", "", xticks=(), yticks=(0, 10, 20), over=0.2)
    for i, n in enumerate(COUNT):
        c.path([f(i - 0.33, 0), f(i + 0.33, 0), f(i + 0.33, n), f(i - 0.33, n)], closed=True, width=0.7, color="#6B4423", fill=tint(CRUST, 0.35))
        c.label(f(i, 0), str(i), pos="below", gap=3, tick=True)
        c.label(f(i, n), str(n), pos="above", gap=2, tick=True)
    c.text((10.8, 2.02), "loaves on the shelf", pos="center")
    card(c, 0.2, 0.3, 13.2, 1.25, color=WOOD)
    c.text((0.55, 0.78), "the book of the day", pos="right", gap=0, color="muted")
    c.text((12.9, 0.78), "small round loaves sold: 1000", pos="left", gap=0)
