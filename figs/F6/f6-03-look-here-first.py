"""F6, Chapter 3, fig:scp-look-first. The end of the sentence of page 354, typed again; the last line is marked."""

from _f6_03 import SOURCE, WIDE, canvas, figure, page, say


@figure("f6-03-look-here-first", size=(WIDE, 1.75), aspect="auto", kind="drawing",
        alt="A piece of an old page with three typed lines: now whether there be any one such body, to be constantly met with in all, and each, of those that are said to be Elemented bodies, "
            "is the thing I now question. The last line is on a blue ground, with the words: this line is often left out.")
def look(c):
    canvas(c, WIDE, 1.75)
    at = page(c, 0.2, 0.3, 7.9, 4.15, ["now whether there be any one such body", "to be constantly met with in all, and each,", "of those that are said to be",
                                      "Elemented bodies,", r"\textbf{is the thing I now question.}"], "Boyle, page 354", [(5, SOURCE)])
    c.path([(8.05, at[5]), (8.6, at[5] )], color=SOURCE, width=1.4, arrow="<-")
    say(c, 8.7, at[5] + 0.2, ["This line is", "often left out."], pos="right", color=SOURCE)
