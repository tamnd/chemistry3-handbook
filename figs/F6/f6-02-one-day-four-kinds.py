"""F6, Chapter 2, fig:alc-day. One day put together from several texts, with the four kinds of work as marks."""

from _f6_02 import FULL, GREY, KINDS, W, card, figure, mark, page, say

DAY = (("morning", "a workbook", ["75 notes on metals,", "15 on writing,", "11 on purple cloth"], ("craft", "business")),
       ("noon", "a talk on a vessel", ["how three tubes", "are fastened, and", "who is right"], ("craft",)),
       ("afternoon", "money and the king", ["who works for himself", "is punished"], ("business",)),
       ("night", "a dream", ["a man of copper", "becomes a man", "of silver"], ("hope", "craft")))


@figure("f6-02-one-day-four-kinds", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Four cards along an arrow of time. Morning: a workbook with 75 notes on metals, 15 on writing and 11 on purple cloth, marked craft and business. Noon: a talk on a vessel, craft. "
            "Afternoon: money and the king, business. Night: a dream, hope and craft. Below, the four marks: craft, medicine, hope, business. Medicine has no card on this day.")
def day(c):
    page(c, FULL, 2.35)
    w = (W - 0.2) / 4
    c.path([(0.2, 5.35), (W - 0.15, 5.35)], color=GREY, width=1.2, arrow="->")
    for k, (when, what, lines, kinds) in enumerate(DAY):
        x0 = 0.1 + k * w
        x = x0 + w / 2
        c.circle((x, 5.35), 0.09, color=GREY, fill=GREY, width=0.3)
        say(c, x, 5.68, when, color=GREY)
        card(c, x0 + 0.06, 1.2, x0 + w - 0.06, 5.05, KINDS[kinds[0]][0], 0.94, 1.0)
        say(c, x, 4.68, r"\textbf{" + what + "}")
        say(c, x, 4.05, lines)
        for i, kind in enumerate(kinds):
            y = 2.15 - 0.5 * i
            mark(c, x - 0.85, y, kind)
            say(c, x - 0.6, y, kind, pos="right", color=KINDS[kind][0])
    say(c, 0.25, 0.55, "Four kinds of work:", pos="right")
    for k, kind in enumerate(KINDS):
        x = 4.1 + 2.35 * k
        mark(c, x, 0.55, kind)
        say(c, x + 0.27, 0.55, kind, pos="right", color=KINDS[kind][0])
