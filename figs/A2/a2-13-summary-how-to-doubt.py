"""A2, Chapter 13, fig:wrg-summary. The way from a structure that fits to a verdict with its doubt."""

from _a2_13 import A, B, FULL, GREY, STRUT, box, figure, link, page


@figure("a2-13-summary-how-to-doubt", size=(FULL, 2.9), aspect="auto", kind="story",
        alt="A way with seven boxes. A structure fits. Then five tests: a suspect outside the list, a line without an atom, a "
            "forecast, a wider error, another reader. The last box is the verdict with four parts: fits, excluded, open, would change it. "
            "A dashed arrow with the words a new suspect leads from the tests back to the start.")
def summary_how_to_doubt(c):
    page(c, FULL, 2.9)
    start = box(c, 1.75, 6.0, 3.3, 1.3, ["a structure fits,", "a good feeling"], colour=GREY)
    one = box(c, 6.6, 6.0, 3.5, 1.3, ["1 a suspect", "outside the list?"], colour=A)
    two = box(c, 11.55, 6.0, 3.5, 1.3, ["2 a line that", "nothing explains?"], colour=A)
    three = box(c, 11.55, 3.75, 3.5, 1.3, ["3 a forecast", "that came true?"], colour=A)
    four = box(c, 6.6, 3.75, 3.5, 1.3, ["4 the same at", "twice the error?"], colour=A)
    five = box(c, 1.75, 3.75, 3.3, 1.3, ["5 what does another", "reader see?"], colour=A)
    end = box(c, 6.6, 1.0, 13.0, 1.5, ["the verdict with its doubt:", "what fits, what is excluded, what is open, what would change it"], colour=A, strong=True)
    link(c, start, one)
    link(c, one, two)
    link(c, two, three)
    link(c, three, four)
    link(c, four, five)
    link(c, five, (1.75, end[1], 3.3, end[3]))
    link(c, five, start, colour=B, dash="dashed")
    c.text((1.95, 4.88), STRUT + "a new suspect", pos="right", gap=0, color=B)
