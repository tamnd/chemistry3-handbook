"""T4, Chapter 11, fig:btx-problem-fixed-pair. Price of phenol on the line of no profit, against the price of propanone. Invented."""

from _t4_11 import CUM, LINE, OXY, PHE, PRO, RIGHT, WRONG, figure, page, plot, words

H, W = 3.0, 4.92
A, B, COST = PHE / CUM, PRO / CUM, 95
LINE = lambda p: (COST - B * p) / A                                        # noqa: E731
assert (round(LINE(60)), round(LINE(0)), round(LINE(-20))) == (84, 121, 134)


@figure("t4-11-problem-fixed-pair", size=(W, H), kind="graph", aspect="auto",
        alt="A straight line that falls from 121 for phenol when propanone costs nothing to 60 when propanone costs 100. Above the line the plant earns, below it the plant loses.")
def draw(c):
    page(c, W, H)
    at = plot(c, (1.7, 1.45, 11.7, 6.9), (0, 100), (0, 140), xticks=range(0, 101, 20), yticks=range(0, 141, 20), xlabel="price of propanone (invented)", ylabel="price that phenol must have (invented)", grid=True)
    c.segment(at(0, LINE(0)), at(100, LINE(100)), color=OXY, width=1.8)
    words(c, *at(66, 112), "the plant earns", colour=RIGHT)
    words(c, *at(30, 50), "the plant loses", colour=WRONG)
