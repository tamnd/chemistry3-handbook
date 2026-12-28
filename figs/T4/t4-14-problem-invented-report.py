"""T4, Chapter 14, fig:rtk-problem-invented-report. For a problem: an invented report on one page, with dates."""

from _t4_14 import FULL, GREY, MASS, figure, page, paper, words

ROWS = (("January", "The firm sells the second pump. There is no spare one."), ("March", "A road is built. The siren is taken off its mast for it."), ("April", "The insurer asks for a test of the wall. Nobody answers."),
        ("June", "The leader of the shift retires. The post stays empty."), ("9 August", "The pump stops at night. The tank for waste water runs over."), ("", "The wall has a crack, and the water reaches the river."),
        ("10 August", "The village downstream reads it in the newspaper."))


@figure("t4-14-problem-invented-report", size=(FULL, 2.6), kind="drawing",
        alt="An invented report with dates. January: the second pump is sold. March: the siren is taken off its mast for a road. April: the insurer asks for a test of the wall and nobody answers. June: the leader of the shift retires and the post stays empty. 9 August: the pump stops at night, the tank for waste water runs over, the wall has a crack, and the water reaches the river. 10 August: the village downstream reads it in the newspaper.")
def views(c):
    page(c, FULL, 2.6)
    paper(c, 0.4, 0.2, 13.2, 6.4, GREY, "Report on a tank for waste water (invented)")
    for i, (when, what) in enumerate(ROWS):
        words(c, 0.8, 5.3 - 0.72 * i, when, pos="right", colour=MASS, gap=0)
        words(c, 3.0, 5.3 - 0.72 * i, what, pos="right", gap=0)
