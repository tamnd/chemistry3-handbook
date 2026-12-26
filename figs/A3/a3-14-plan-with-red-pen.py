"""A3, Chapter 14: plan with red pen."""

from _a3_14 import INK, METAL, WRONG, lines, page, words
from chb.figlib import FULL, figure


@figure("a3-14-plan-with-red-pen", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A page with four lines and four red marks. 1: question, is the water good? 2: instrument, a mass spectrometer, because "
            "it has the lowest limit. 3: sample, one bottle in the evening, after an hour of running water. 4: the way, bottle, "
            "acid, machine, number; there is no blank.")
def plan_with_red_pen(c):
    page(c, FULL, 2.9)
    c.rounded_rect(0.2, 0.25, 13.2, 7.1, 0.12, color=INK, width=1.2, fill="white")
    words(c, 0.6, 6.6, "Plan: iron in the tap water of an old house", pos="right")
    c.segment((0.6, 6.25), (12.8, 6.25), color=METAL, width=0.8)
    for k, (t, rows, note) in enumerate((("Question", ["Is the water good?"], ["a wish: how", "much iron?"]), ("Instrument", ["mass spectrometer, because", "it has the lowest limit"], ["chosen from", "the wrong end"]),
                                         ("Sample", ["one bottle in the evening, after", "an hour of running water"], ["the stains come", "in the morning"]), ("Way", ["bottle, acid, machine, number"], ["where is", "the blank?"]))):
        y = 5.5 - 1.45 * k
        words(c, 0.6, y, t, "mutedtext", "right")
        lines(c, 2.75, y + 0.21 * (len(rows) - 1), rows, pos="right")
        c.circle((9.2, y), 0.33, fill="white", color=WRONG, width=1.6)
        words(c, 9.2, y, str(k + 1), WRONG)
        lines(c, 9.75, y + 0.21, note, WRONG, "right")
