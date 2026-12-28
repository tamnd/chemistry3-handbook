"""M3, Chapter 13. The log book of an invented ride: eleven equal lines and one other."""

from _m3 import BACK, CRACK, FILL, GREY, LINE, page, panel, rect, says, tint, words

from chb.figlib import FULL, figure


@figure("m3-13-opening-log-book", size=(FULL, 3.35), kind="drawing",
        alt="Drawing of an open log book with twelve lines. In the years 1 to 11 each line says: looked at, nothing found. In year "
            "12 it says: the axle is in two. Beside it a card with the title: what nobody wrote. Twelve bars show the turns so far, "
            "and they grow from 0.1 million in year 1 to 1.2 million in year 12.")
def views(c):
    page(c, FULL, 3.35)
    c.rounded_rect(0.35, 0.35, 7.55, 8.2, 0.12, color=LINE, width=1.4, fill="#FFFBEB", layer=BACK)
    words(c, 3.95, 7.8, "Log book of the axle")
    c.segment((0.6, 7.45), (7.3, 7.45), color=LINE, width=0.9)
    for k in range(12):
        y = 7.1 - 0.55 * k
        last = k == 11
        words(c, 0.7, y, f"year {k + 1}", pos="right", gap=0, colour="mutedtext")
        words(c, 2.2, y, "the axle is in two" if last else "looked at, nothing found", pos="right", gap=0, colour=CRACK if last else "ink")
        c.segment((0.6, y - 0.27), (7.3, y - 0.27), color="light", width=0.7)
    panel(c, 8.0, 0.35, 13.15, 8.2, colour=CRACK, share=0.95)
    words(c, 10.57, 7.72, ["What nobody wrote:", "the turns so far"])
    for k in range(12):
        n = 0.1 * (k + 1)
        x = 8.45 + 0.375 * k
        rect(c, x, 1.55, x + 0.27, 1.55 + 4.0 * n, colour=CRACK if k == 11 else GREY, width=0.8, fill=tint(CRACK if k == 11 else GREY, 0.55), layer=FILL)
    c.segment((8.35, 1.55), (12.95, 1.55), width=1.0)
    words(c, 8.6, 1.22, "1")
    words(c, 12.7, 1.22, "12")
    words(c, 10.6, 1.22, "year")
    words(c, 8.35, 3.75, "0.1 million", pos="right", gap=0)
    c.segment((8.58, 3.5), (8.58, 2.05), color=GREY, width=0.8)
    words(c, 11.95, 6.62, "1.2 million", colour=CRACK)
    says(c, 13.0, 0.68, "invented")
