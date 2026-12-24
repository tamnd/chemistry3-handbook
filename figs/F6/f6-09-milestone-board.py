"""F6, Chapter 9, fig:crd-board. The board of the game under aluminium: four cards with weight and density, and two empty places."""

from _f6_09 import GREY, INK, SLIP, SOURCE, WEIGHT, box, empty, figure, page, say, tint

WIDTH = 0.9 * 5.3
DENSITY = {"Al": "2.6", "In": "7.4", "Zn": "7.1", "As": "5.65"}


@figure("f6-09-milestone-board", size=(WIDTH, 2.55), aspect="auto", kind="periodic-table",
        alt="A board. A blue line goes down from aluminium, 27.4 and 2.6, through the place with the question mark to indium, where 75.6 is crossed out, with 7.4 below. "
            "A black line goes from zinc, 65.2 and 7.1, through the question mark and a second empty place of equal width to arsenic, 75 and 5.65.")
def board(c):
    page(c, WIDTH, 2.55)
    w, h = 1.75, 1.45
    x, y = (lambda j: 1.35 + 2.9 * j), (lambda i: 5.45 - 2.17 * i)
    c.segment((x(1), y(0)), (x(1), y(2)), color=SOURCE, width=2.6)
    c.segment((x(0), y(1)), (x(3), y(1)), color=INK, width=2.6)
    for s, j, i in (("Al", 1, 0), ("In", 1, 2), ("Zn", 0, 1), ("As", 3, 1)):
        colour = SOURCE if i != 1 else INK
        box(c, x(j) - w / 2, y(i) - h / 2, x(j) + w / 2, y(i) + h / 2, colour, "white", 1.4)
        say(c, x(j), y(i) + 0.45, rf"\textbf{{{s}}}", size="small")
        say(c, x(j), y(i), WEIGHT[s])
        say(c, x(j), y(i) - 0.45, DENSITY[s] + r" g/cm$^3$")
        if s == "In":
            c.segment((x(j) - 0.4, y(i) - 0.05), (x(j) + 0.4, y(i) + 0.07), color=SLIP, width=1.4)
    empty(c, x(1), y(1), "?", w=w, h=h, color=SOURCE, fill=tint(SOURCE, 0.9))
    empty(c, x(2), y(1), "", w=w, h=h)
    say(c, x(1) + 1.1, y(0) + 0.2, ["player A:", "the column"], pos="right", color=SOURCE)
    say(c, x(1) + 1.1, y(2) + 0.2, ["mend this card first:", "37.8 to 8, and the oxide", r"is $\mathrm{In_2O_3}$"], pos="right", color=SLIP)
    say(c, x(3), y(1) + 1.45, ["player B:", "the row"])
    say(c, 0.48, y(2) + 0.2, ["weight above,", "density below"], pos="right", color=GREY)
