"""F6, Chapter 12, fig:brd-whose-bread. Whom Crookes counts and whom he does not, in his own words."""

from _f6_12 import FULL, SLIP, SOURCE, bold, figure, page, paper, say


@figure("f6-12-whose-bread", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Two old sheets of paper. Left, counted, 516.5 million: Wheat is the food of the great Caucasian race; the peoples of Europe; the white inhabitants of America, Australia and the colonies. Right, not counted, no number: "
            "vastly superior to us in numbers; corn, rice and millet; and people in India, who ate seven eighths of the wheat that grew there.")
def whose(c):
    page(c, FULL, 2.7)
    say(c, 3.3, 6.5, bold("in the sum: 516.5 million"), color=SOURCE, size="small")
    say(c, 10.15, 6.5, bold("not in the sum: no number"), color=SLIP, size="small")
    paper(c, 0.1, 0.1, 6.5, 6.1, ["the bread-eaters are those", "``of the great Caucasian race''", None, "the peoples of Europe,", "and the white inhabitants", "of America, Australia", "and the colonies"], "Crookes 1899, page 8", ((2, SOURCE),), 0.56, "small")
    paper(c, 6.95, 0.1, 13.36, 6.1, ["``vastly superior to us in numbers''", None, "eaters of corn, rice and millet", None, "people in India, who ate", "seven eighths of the wheat", "that grew there"], "pages 30, 31 and 34", ((1, SLIP),), 0.56, "small")
