"""F2, Chapter 6, fig:bat-stop-list. A heated flask boils much too hard: what goes away, what goes on, and what it does."""

from _f2_06 import HOT, tint

from chb.figlib import FULL, figure

STOP = (("no more reagent", "no new heat goes in"), ("the hot bath goes down", "the glass gets no more heat"))
GO = (("the bar keeps turning", "no hot place can hide"), ("the cooling water keeps running", "the vapour comes back"))


@figure("f2-06-stop-list", size=(FULL, 2.5), aspect="auto", kind="map",
        alt="Two columns. Stops at once: the reagent, so that no new heat goes in, and the hot bath, which goes down, so that the glass gets no more heat. Goes on: the stirring bar, so that no hot place can hide, "
            "and the cooling water, so that the vapour comes back.")
def stop(c):
    c.view(0, 16, 0, 6.2)
    for x, head, colour, rows in ((0.1, "stops at once", HOT, STOP), (8.2, "goes on", "#0F6868", GO)):
        c.text((x + 3.85, 5.7), head, gap=0, color=colour)
        for i, (what, why) in enumerate(rows):
            y = 2.9 - 2.6 * i
            c.rounded_rect(x, y, x + 7.7, y + 2.2, 0.15, fill=tint(colour, 0.88), color=colour, width=1.2)
            c.text((x + 3.85, y + 1.5), r"\strut " + what, gap=0, color=colour)
            c.text((x + 3.85, y + 0.65), r"\strut " + why, gap=0, size="small")
