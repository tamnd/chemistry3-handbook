"""F6, Chapter 2, fig:alc-who-quotes. The hands between Maria and us (Berthelot and Ruelle 1887)."""

from _f6_02 import FULL, GREY, SOURCE, W, card, figure, page, say, span, when

STOPS = ((300, "Zosimos", ["quotes what", "he chooses"]), (775, "a collector", ["in Constantinople", "puts books together"]),
         (1000, "a copyist", ["writes the book", "now in Venice"]), (1887, "a printer", ["in Paris", "sets the Greek"]))


@figure("f6-02-who-quotes-whom", size=(FULL, 2.2), aspect="auto", kind="story",
        alt="A line of time from the year 0 to 2000. Before Zosimos a dashed bar with a question mark stands for Maria. Then come Zosimos about 300, a collector in Constantinople between 700 and 900, "
            "a copyist between 950 and 1100 whose book is now in Venice, a printer in Paris in 1887, and we. Each is joined to the next one by an arrow.")
def quotes(c):
    page(c, FULL, 2.2)
    at = when(c, 0.7, W - 0.7, 1.0, 0, 2000, (0, 500, 1000, 1500, 2000))
    span(c, at(-60), at(280), 1.55, GREY, 0.4, known=False)
    say(c, at(110), 1.55, "Maria?", color=GREY)
    span(c, at(700), at(900), 1.55, SOURCE, 0.3)
    span(c, at(950), at(1100), 1.55, SOURCE, 0.3)
    for y in (300, 1887):
        c.circle((at(y), 1.55), 0.12, color=SOURCE, fill=SOURCE, width=0.4)
    boxes = [(0.1, 2.3, "Maria", ["wrote or said", "something"], GREY, at(110)), (2.45, 4.65, "Zosimos", STOPS[0][2], SOURCE, at(300)),
             (4.8, 7.8, "a collector", STOPS[1][2], SOURCE, at(800)), (7.95, 10.4, "a copyist", STOPS[2][2], SOURCE, at(1025)),
             (10.55, 12.55, "a printer", STOPS[3][2], SOURCE, at(1887))]
    for k, (a, b, name, words, colour, x) in enumerate(boxes):
        card(c, a, 3.15, b, 4.85, colour, 0.93, dash="dashed" if k == 0 else "solid")
        m = (a + b) / 2
        say(c, m, 4.5, r"\textbf{" + name + "}", color=colour)
        say(c, m, 3.98, words)
        c.segment((m, 3.13), (x, 1.75), color=colour, width=0.7)
        q = boxes[k + 1][0] if k < 4 else W - 0.55
        c.path([(m, 4.9), (m, 5.25), (((boxes[k + 1][0] + boxes[k + 1][1]) / 2) if k < 4 else W - 0.4, 5.25),
                (((boxes[k + 1][0] + boxes[k + 1][1]) / 2) if k < 4 else W - 0.4, 4.92)], color="ink", width=1.0, arrow="->")
    say(c, W - 0.4, 4.6, "we", color="ink")
