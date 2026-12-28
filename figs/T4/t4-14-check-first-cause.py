"""T4, Chapter 14, fig:rtk-check-first-cause. Check question: an invented report of six lines."""

from _t4_14 import FULL, GREY, figure, page, paper, words

LINES = ("1  In March the alarm of the cold store is switched off. It rang too often.", "2  In May the workshop that changes old hoses is closed to save money.",
         "3  In July a hose is two years past its date. Nobody has the list any more.", "4  In August the door to the yard is locked, for things were stolen.",
         "5  On 3 September a worker drives a fork lift against the hose. It bursts.", "6  Three people reach the open air late, for the way was longer.")


@figure("t4-14-check-first-cause", size=(FULL, 2.2), kind="drawing",
        alt="An invented report with six lines. In March the alarm is switched off because it rang too often. In May the workshop for hoses is closed. In July a hose is two years past its date. In August the door to the yard is locked. On 3 September a worker drives a fork lift against the hose. Three people reach the open air late.")
def views(c):
    page(c, FULL, 2.2)
    paper(c, 0.4, 0.2, 13.2, 5.4, GREY, "Report on the cold store of a dairy (invented)")
    for i, t in enumerate(LINES):
        words(c, 0.8, 4.3 - 0.7 * i, t, pos="right", gap=0)
