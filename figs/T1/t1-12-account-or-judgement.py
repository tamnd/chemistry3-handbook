"""T1, Chapter 12, Section 5. Ten sentences: sums, judgements, and the mixed ones between them. All written for this book."""

from _t1 import page
from _t1_12 import BILL, GREY, MASS, panel, tint, words

from chb.figlib import FULL, figure

H = 3.5
COLUMNS = [("a sum", MASS, [["1.48 t of carbon dioxide", "leave with each tonne."], ["At 4200 hours a tonne", "costs 586 dollars."],
                            ["The ten small plants cost", "2.5 times as much."], ["Plant B is cheaper", "from 70 dollars on."]]),
           ("mixed", GREY, [["Plant B is too dear."], ["The plant wastes", "a lot of good gas."], ["A small plant", "is not worth it."]]),
           ("a judgement", BILL, [["The lake should", "count, too."], ["The town needs", "these workplaces."], ["Fifty dollars", "are not enough."]])]


@figure("t1-12-account-or-judgement", size=(FULL, H), kind="drawing",
        alt="Three columns of cards. A sum: 1.48 t of carbon dioxide leave with each tonne; at 4200 hours a tonne costs 586 dollars; the ten small plants cost 2.5 times as much; plant B is cheaper from 70 dollars on. Mixed: plant B is too dear; the plant wastes a lot of good gas; a small plant is not worth it. A judgement: the lake should count, too; the town needs these workplaces; fifty dollars are not enough.")
def way(c):
    page(c, FULL, H)
    for k, (title, colour, cards) in enumerate(COLUMNS):
        x0 = 0.1 + 4.48 * k
        x1 = x0 + 4.3
        panel(c, x0, 0.1, x1, 8.75, colour=colour)
        words(c, (x0 + x1) / 2, 8.35, title, colour=colour)
        step = 1.95
        top = 7.95 if len(cards) == 4 else 7.95 - step / 2
        for j, lines in enumerate(cards):
            y = top - step * j
            c.rounded_rect(x0 + 0.12, y - 1.6, x1 - 0.12, y, 0.12, color=colour, width=0.9, fill=tint(colour, 0.99))
            words(c, (x0 + x1) / 2, y - 0.8, lines, line=0.45)
