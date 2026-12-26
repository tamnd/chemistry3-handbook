"""A3, Chapter 10: check what a pair proves."""

from _a3_10 import ANALYTE, GREY, INK, METAL, lines, page, tint, words
from chb.figlib import FULL, figure


@figure("a3-10-check-what-a-pair-proves", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Four sentences of a report, each with an empty box. The sample holds something that gives 195 and 138 at the time of "
            "caffeine. The sample holds caffeine and nothing else. The signal is zero, so there is no caffeine in it. The "
            "instrument has weighed 2.1 micrograms of caffeine.")
def check_what_a_pair_proves(c):
    page(c, FULL, 2.4)
    for k, t in enumerate((["The sample holds something that gives 195 and 138", "at the time of caffeine."], ["The sample holds caffeine and nothing else."], ["The signal is zero, so there is no caffeine in it."], ["The instrument has weighed 2.1 µg of caffeine."])):
        y = 5.3 - 1.42 * k
        c.rounded_rect(0.2, y - 0.58, 10.9, y + 0.58, 0.12, fill=tint(GREY, 0.93), color=METAL, width=0.8)
        words(c, 0.6, y, str(k + 1), ANALYTE)
        lines(c, 1.1, y + 0.21 * (len(t) - 1), t, pos="right")
        c.rounded_rect(11.2, y - 0.58, 13.25, y + 0.58, 0.12, fill="white", color=INK, width=0.9, dash="dashed")
