"""T4, Chapter 14, fig:rtk-pipe-that-was-a-patch. Flixborough: a row of vessels, one is taken out, and a pipe takes its place. No size and no substance is given."""

from _t4_14 import BACK, FILL, FULL, GREY, MARK, MASS, WRONG, arrow, figure, layer, page, rect, row, says, table, tint, words


@figure("t4-14-pipe-that-was-a-patch", size=(FULL, 2.6), kind="drawing",
        alt="Six vessels stand in a row, each a little lower than the one before. The fifth is missing, and a bent pipe goes over the gap. Three questions stand beside it: a drawing, only with chalk on the floor; a calculation, none; a full test before the start, none.")
def views(c):
    page(c, FULL, 2.6)
    row(c, 0.3, 8.3, 1.0, "ink")
    for i in range(6):
        x, y = 0.95 + 1.32 * i, 3.1 - 0.16 * i
        if i == 4:
            rect(c, x - 0.42, 1.0, x + 0.42, y + 1.0, colour=GREY, width=0.8, layer=BACK)
            words(c, x, 1.6, "gone", colour="mutedtext")
            continue
        c.rounded_rect(x - 0.45, 1.0, x + 0.45, y + 1.0, 0.18, color=MASS, width=1.2, fill=tint(MASS, 0.75), layer=FILL)
        if i in (0, 1, 2):
            c.segment((x + 0.45, y + 0.35), (x + 0.87, y + 0.35), color=MASS, width=4.0, layer=BACK)
    c.path([(5.35, 2.95), (5.75, 2.95), (6.25, 2.6), (6.75, 2.6), (7.12, 2.6)], color=WRONG, width=5.5, layer=MARK)
    c.path([(6.1, 5.0), (6.1, 3.05)], color=WRONG, width=1.1, arrow="->")
    words(c, 6.1, 5.35, "the pipe that was put in", colour=WRONG)
    table(c, 8.45, 5.5, (2.15, 2.75), (("was there", "answer"), ("a drawing?", "chalk on the floor"), ("a calculation?", "none"), ("a full test?", "none")), h=0.85)
    says(c, 8.3, 0.5, "drawn, without a scale")
