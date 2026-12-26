"""T3, Chapter 3, fig:cta-check-counted. Three sentences without their words."""

from _t3 import GREY, page, says, tint, words

from chb.figlib import figure


@figure("t3-03-check-what-was-counted", size=(5.3, 2.6), kind="drawing",
        alt="Three slips of paper. Report 1: Our E factor is 3. Report 2: PMI fell from 60 to 40. Report 3: The plant makes 45 kilograms of waste for each kilogram of product.")
def three(c):
    page(c, 5.3, 2.6)
    for i, (head, lines) in enumerate((("report 1", ["Our E factor is 3."]), ("report 2", ["PMI fell from 60", "to 40 in one year."]), ("report 3", ["For each kilogram the", "plant makes 45 kg", "of waste."]))):
        x = 2.35 + 4.38 * i
        c.polygon([(x - 2.05, 1.3), (x + 2.05, 1.3), (x + 2.05, 5.6), (x - 2.05, 5.6)], fill=tint(GREY, 0.94), color=GREY, width=0.8)
        words(c, x, 5.05, head, colour="mutedtext")
        words(c, x, 3.4, lines, line=0.5)
    says(c, 13.2, 0.4, "invented")
