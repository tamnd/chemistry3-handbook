"""P4, Chapter 15, fig:clo-three-views. The clock as a colour, as a hidden molecule at a fork, and as two lines."""

from _p4_15 import BLUE, CLEAR, FULL, HIDDEN, HOI, IOD, IOD2, NEW, OLD, PER, beaker, frame, page, pill, tint, wait_new, wait_old

from chb.figlib import figure


@figure("p4-15-three-views-clock",
        size=(FULL, 2.5),
        aspect="auto",
        kind="three-views",
        alt="Three pictures. Left, a glass that is clear and later the same glass, dark blue. Middle, the hidden molecule HOI with "
        "two roads: with an iodide ion forward to iodine, with a peroxide molecule back to iodide. Right, the wait against the "
        "peroxide from 35 to 176 millimoles per litre: one law gives a flat line at 478 seconds, the other falls from 774 to "
        "149 seconds.")
def three_views_clock(c):
    page(c, FULL, 2.5)
    for x, words in ((1.6, "what you see"), (5.95, "what meets"), (11.3, "what you write")):
        c.text((x, 6.05), words, pos="center", color="muted")
    for x in (3.25, 8.65):
        c.segment((x, 0.3), (x, 6.2), color="light", width=0.6)
    for y, fill, words in ((3.75, CLEAR, "clear"), (0.85, tint(BLUE, 0.25), "blue")):
        beaker(c, 1.6, y, 1.6, 1.6, fill=fill)
        c.text((1.6, y - 0.32), words, pos="center")
    c.path([(2.75, 4.3), (2.95, 3.35), (2.75, 2.3)], color="muted", width=1.0, arrow="->", smooth=True)
    pill(c, 5.95, 3.15, HOI, HIDDEN, 1.5, 0.75)
    for y, s, word, partner, col, end in ((4.7, 1, "forward", IOD, NEW, IOD2), (1.6, -1, "back", PER, OLD, IOD)):
        c.path([(5.95, 3.15 + s * 0.45), (5.95, y - s * 0.32)], color=col, width=1.4, arrow="->")
        pill(c, 5.95, y + s * 0.02, end, col, 1.1, 0.6)
        c.label((6.1, (3.15 + y) / 2 + s * 0.05), "+\\;" + partner, pos="right", gap=2, color=col)
        c.text((5.8, (3.15 + y) / 2 + s * 0.05), word, pos="left", gap=2, color=col)
    f = frame(c, (0, 200), (0, 900), (9.75, 1.2, 12.55, 4.9))
    f.axes("[" + PER + "]", "t_\\mathrm{s}", "", "s", xticks=(0, 100, 200), yticks=(0, 300, 600, 900), over=0.2)
    c.text((11.1, 0.25), "mmol/L", pos="center", color="muted")
    f.curve(lambda p: wait_new(p * 15 / 882), 31, 185, color=NEW, width=1.6)
    f.curve(lambda p: wait_old(), 31, 185, color=OLD, width=1.6)
    c.text(f(190, 535), "2019", pos="left", gap=0, color=OLD)
    c.text(f(190, 260), "2025", pos="left", gap=0, color=NEW)
