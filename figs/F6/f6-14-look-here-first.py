"""F6, Chapter 14, fig:wim-look-first. An invented page: the names at the top and the small print at the end."""

from _f6_14 import FULL, GREY, INK, SLIP, SOFT, SOURCE, arrow, bold, box, figure, page, paper, say


@figure("f6-14-look-here-first", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="An invented page of a journal. At the top stand the title and two names. In the middle are lines of print. At the end stands in small letters a thanks for the weighings and for the furnace, and an orange frame lies around it with the words: look here first.")
def look(c):
    page(c, FULL, 2.2)
    paper(c, 0.6, 0.2, 8.8, 5.4, [None])
    say(c, 4.7, 4.9, bold("On the Weight of a Rare Earth"), size="small")
    say(c, 4.7, 4.42, "by Professor A. Great and Dr B. Known", size="small")
    for k in range(6):
        c.segment((1.1, 3.85 - 0.3 * k), (8.3 - (2.0 if k == 5 else 0), 3.85 - 0.3 * k), color=SOFT, width=1.8)
    say(c, 1.1, 1.75, ["The authors thank Miss E. Small for 214 weighings", "and Mr Carl for the care of the furnace."], pos="right", color=INK)
    say(c, 1.1, 0.6, "invented page", pos="right", color=GREY)
    box(c, 0.9, 1.05, 8.5, 2.05, SLIP, None, 1.8)
    say(c, 9.6, 4.65, ["what everybody", "copies"], pos="right", color=SOURCE)
    arrow(c, (9.5, 4.45), (8.0, 4.45), SOURCE)
    say(c, 9.6, 1.75, [bold("look here first")], pos="right", color=SLIP)
    say(c, 9.6, 1.33, "two people more", pos="right", color=SLIP)
    arrow(c, (9.5, 1.55), (8.6, 1.55), SLIP)
