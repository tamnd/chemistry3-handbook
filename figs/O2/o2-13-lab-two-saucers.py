"""O2, Chapter 13, fig:sug-two-saucers. The plan of the lab: two saucers under paper, a label, and empty squares for eight days."""

from _o2_13 import GREY, HONEY, OUT, SYRUP, oval, page, say, tint

from chb.figlib import FULL, figure

H = 2.75


@figure("o2-13-lab-two-saucers", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two saucers on a shelf, the left one with a thin layer of syrup of table sugar, the right one with a thin layer of honey. A sheet of paper lies loosely over each. Between them stands a slip with the words LAB, do not eat. Below, a row of eight empty squares for each saucer, for day 0 to day 7.")
def saucers(c):
    page(c, FULL, H)
    c.segment((0.3, 4.2), (13.16, 4.2), color=GREY, width=1.6)
    for x, fill, words in ((2.9, SYRUP, "table sugar and water"), (10.5, HONEY, "honey")):
        c.polygon([(x - 0.8, 4.24), (x + 0.8, 4.24), (x + 1.9, 4.85), (x - 1.9, 4.85)], color=GREY, width=1.2, fill="white")
        oval(c, (x, 4.85), 1.9, 0.3, fill="white", width=1.2)
        oval(c, (x, 4.83), 1.45, 0.2, fill=fill, width=0.6)
        c.polygon([(x - 2.2, 5.35), (x + 1.7, 5.35), (x + 2.35, 5.85), (x - 1.55, 5.85)], color=GREY, width=0.9, fill=tint(GREY, 0.93))
        say(c, x + 0.05, 5.6, "paper", GREY)
        say(c, x, 6.4, words)
    c.polygon([(5.5, 4.24), (7.96, 4.24), (7.86, 5.55), (5.6, 5.55)], color=OUT, width=1.2, fill="white")
    say(c, 6.73, 5.2, r"\textbf{LAB}", OUT)
    say(c, 6.73, 4.68, "do not eat", OUT)
    for n in range(8):
        x = 3.0 + 1.3 * n
        say(c, x + 0.5, 3.5, f"day {n}" if n == 0 else str(n))
        for y in (2.05, 0.75):
            c.rounded_rect(x, y, x + 1.0, y + 1.0, 0.06, color="ink", width=0.8, fill="white")
    say(c, 0.2, 2.55, "table sugar", pos="right")
    say(c, 0.2, 1.25, "honey", pos="right")
    say(c, 13.3, 0.35, "draw what you see through the lens", GREY, "left")
