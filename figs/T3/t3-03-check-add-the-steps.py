"""T3, Chapter 3, fig:cta-check-steps. Check question: which sum is right?"""

from _t3 import GREY, MASS, arrow, page, says, tint, words

from chb.figlib import figure


@figure("t3-03-check-add-the-steps", size=(5.3, 2.6), kind="drawing",
        alt="Step 1 with E of 4 gives 2 kilograms to step 2 with E of 10, which gives 1 kilogram of the last product. Three sums stand below. A: 4 and 10 is 14. B: 4 times 2 and 10 is 18. C: 5 times 2 and 10 is 20.")
def check(c):
    page(c, 5.3, 2.6)
    for x, t in ((3.4, ["step 1", "E = 4"]), (8.4, ["step 2", "E = 10"])):
        c.rounded_rect(x - 1.1, 4.3, x + 1.1, 5.7, 0.12, color="ink", width=1.1, fill=tint(GREY, 0.92))
        words(c, x, 5.0, t, line=0.5)
    arrow(c, [(1.2, 5.0), (2.3, 5.0)])
    arrow(c, [(4.5, 5.0), (7.3, 5.0)])
    words(c, 5.9, 5.3, "2 kg", colour=MASS)
    arrow(c, [(8.4, 6.5), (8.4, 5.7)])
    arrow(c, [(9.5, 5.0), (11.0, 5.0)])
    words(c, 11.1, 5.0, "1 kg", pos="right", colour=MASS)
    for x, name, t in ((2.4, "A", "$4 + 10 = 14$"), (6.7, "B", "$4 \\times 2 + 10 = 18$"), (11.0, "C", "$5 \\times 2 + 10 = 20$")):
        c.rounded_rect(x - 1.95, 1.4, x + 1.95, 3.1, 0.08, color=GREY, width=0.7)
        words(c, x, 2.7, name, colour="mutedtext")
        c.text((x, 2.0), t, box=(3.7, 0.7))
    says(c, 13.2, 0.4, "invented")
