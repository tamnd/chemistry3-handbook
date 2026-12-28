"""B3, Chapter 11, fig:gtl-what-they-asked. Nine questions of the years 1974 and 1975 in three groups. The words are ours."""

from _b3 import DNA, page
from _b3_01 import lines, panel, words
from chb.figlib import FULL, figure

GROUPS = (("chemistry has an answer", DNA, (["Is the bond at the", "seam a special one?"], ["Which ends fit", "each other?"], ["Does a cell copy", "a foreign text?"])),
          ("somebody must try it", "#0F6868", (["Can such a cell live", "outside the glass?"], ["Can the text go on", "to another cell?"], ["Does it harm an", "animal or a person?"])),
          ("what do people want?", "#B45309", (["How much risk is", "a result worth?"], ["What should", "nobody do?"], ["Who decides, and", "who is asked?"])))


@figure("b3-11-what-they-asked-1975", size=(FULL, 2.45), aspect="auto", kind="story",
        alt="Three columns with three questions each. Chemistry has an answer: is the bond at the seam a special one, which ends fit, does a cell copy a foreign text. Somebody must try it: can such a cell live outside the glass, can the text go on to another cell, does it harm. What do people want: how much risk is a result worth, what should nobody do, who decides and who is asked.")
def asked(c):
    page(c, FULL, 2.45)
    for k, (name, ink, three) in enumerate(GROUPS):
        x = 0.15 + 4.42 * k
        panel(c, x, 0.15, x + 4.25, 5.3, ink)
        words(c, x + 2.12, 5.7, name, colour=ink)
        for j, two in enumerate(three):
            lines(c, x + 0.3, 4.75 - 1.65 * j, two, "right")
            if j:
                c.segment((x + 0.3, 5.3 - 1.65 * j), (x + 3.95, 5.3 - 1.65 * j), color="#D5D9DE", width=0.7)
