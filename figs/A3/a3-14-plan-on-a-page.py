"""A3, Chapter 14: plan on a page."""

from _a3_14 import ANALYTE, INK, model, page, table
from chb.figlib import FULL, figure


@figure("a3-14-plan-on-a-page", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="A page with seven lines. 1 the question: quinine in this drink, plus or minus 1.7 milligrams per litre. 2 the act: "
            "write to the maker or not. 3 out: flame, plasma, X-rays, scale, gas column and infrared light, with reasons. 4 stays: "
            "the glow; a lamp and colour would count other substances too. 5 the way: 1 part in 25, blank, five standards, one "
            "known addition. 6 the budget: 3.2 milligrams per litre for one group, 1.6 for four. 7 the price: 20 points, 5 hours, a "
            "trained person.")
def plan_on_a_page(c):
    page(c, FULL, 3.3)
    c.rounded_rect(0.2, 0.2, 13.2, 8.15, 0.12, color=INK, width=1.2, fill="white")
    table(c, 0.45, 7.95, (3.0, 9.5), [
        ["1  The question", ["How much quinine is in this drink, ± 1.7 mg/L?", "Is it 65 mg/L, as the label says?"]],
        ["2  The act", "He writes to the maker, or he does not."],
        ["3  Out", ["flame, plasma, X-rays, scale: they do not know molecules;", "gas column: sugar cannot fly; infrared light: too much water"]],
        ["4  Stays", ["the glow; the cheaper lamp without a glow", "would count other substances too"]],
        ["5  The way", ["1 part in 25, a blank, five standards,", "and one drink with a known addition"]],
        ["6  The budget", ["one group 3.2 mg/L, from the scatter of five groups;", "four groups: 1.6 mg/L, and this is less than 1.7"]],
        ["7  The price", ["20 points, 5 hours, a trained person for the lamp", "and the acid"]]], head=False, first="all", colours={(k, 0): ANALYTE for k in range(7)}, row=0.72)
    model(c, 13.0, 0.5, "price: a model")
