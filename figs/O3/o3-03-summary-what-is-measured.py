"""O3, Chapter 3: summary what is measured."""

from _o3_03_draw import FULL, page, card, CENTRE, EMPTY_INK, FULL_INK, words, figure


@figure("o3-03-summary-what-is-measured", size=(FULL, 2.6), aspect="auto", kind="map",
        alt="Three cards. Measured: the height 12.5 kJ/mol, the shape of the gap form, the entropy. Computed, and a "
            "measurement can check it: the shares, the speed, the longer C-H bonds. Chosen, by a rule: the ethane without "
            "loans, so many kJ/mol push, so many kJ/mol loan.")
def summary_what_is_measured(c):
    page(c, FULL, 2.6)
    card(c, 0.2, 5.9, 4.2, 4.3, "measured", ["the hill, 12.5 kJ/mol", "the entropy", "the shape in the gap form", "", "It could come out", "in another way."], colour=CENTRE, line=0.56)
    card(c, 4.7, 5.9, 4.2, 4.3, "computed", ["4 or 5 of 1000 on top", "one passage in 25 ps", "C$-$H longer in the gaps", "", "A measurement", "can check it."], colour=FULL_INK, line=0.56)
    card(c, 9.2, 5.9, 4.2, 4.3, "chosen", ["an ethane without loans", "\"the push is 9\"", "\"the loan is 20.5\"", "", "Nobody can check it", "without the rule."], colour=EMPTY_INK, line=0.56)
    words(c, 6.8, 0.8, "one hill, whoever splits it", "ink")
