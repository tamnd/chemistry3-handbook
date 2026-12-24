"""F6, Chapter 4, fig:phg-translator. The French book of 1788: the page of Kirwan with a note of the translator, and the page of an answer."""

from _f6_04 import CREAM, FULL, GREY, LAVOISIER, PAULZE, WOOD, figure, page, say, tint


@figure("f6-04-translator-with-notes", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="An open book. The left page has a head with the words: Kirwan, in full, many lines, a thin line across, and at the "
            "foot three small lines with the words: note of the translator, in colour. The right page has a head with the words: "
            "the answer, many lines, and at the foot a name line with the words: signed. Beside the book stand the names of the six "
            "who answered.")
def translator_with_notes(c):
    page(c, FULL, 3.1)
    c.polygon([(0.25, 0.4), (4.85, 0.75), (9.45, 0.4), (9.45, 7.3), (4.85, 7.55), (0.25, 7.3)], color=WOOD, fill=tint(WOOD, 0.75), width=1.4)
    for s in (-1, 1):
        c.polygon([(4.85, 0.95), (4.85 + 4.35 * s, 0.62), (4.85 + 4.35 * s, 7.15), (4.85, 7.35)], color=WOOD, fill=CREAM, width=1.0)
    lines = lambda x0, x1, y0, n, colour, step=0.3: [c.segment((x0, y0 - step * k), (x1 - (1.2 if k == n - 1 else 0.12 * ((k * 5) % 3)), y0 - step * k), color=colour, width=1.0) for k in range(n)]
    say(c, 2.65, 6.6, r"\textbf{Kirwan, in full}")
    lines(0.85, 4.5, 6.05, 11, GREY)
    c.segment((0.85, 2.65), (2.4, 2.65), color=PAULZE, width=1.2)
    lines(0.85, 4.5, 2.35, 3, PAULZE, 0.24)
    say(c, 2.65, 1.4, "note of the translator", color=PAULZE)
    say(c, 7.05, 6.6, r"\textbf{the answer}")
    lines(5.2, 8.85, 6.05, 14, GREY)
    say(c, 8.8, 1.55, "signed", pos="left", color=LAVOISIER)
    c.path([(9.6, 1.55), (10.0, 1.55)], color=LAVOISIER, width=1.0)
    say(c, 10.15, 5.0, "One of six:", pos="right", color=LAVOISIER)
    say(c, 10.15, 4.45, ["Guyton", "Lavoisier", "Laplace", "Monge", "Berthollet", "Fourcroy"], pos="right", lead=0.5)
    c.segment((10.0, 5.2), (10.0, 1.55), color=LAVOISIER, width=1.0)
