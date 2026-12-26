"""S14, Chapter 12, fig:des-problem-order-ten. Ten cards to put in order by the temperature at which the solid ends."""

from _s14_12 import PAPER, page, tex, thirty

from chb.figlib import FULL, figure

ORDER = ("KBr", "W", "SnCl4", "Al", "MgO", "CH4", "C", "Na", "NaF", "Hg")


@figure("s14-12-problem-order-ten", size=(FULL, 1.45), kind="drawing",
        alt="Ten cards in two rows with formulas and names and no numbers: potassium bromide, tungsten, tin(IV) chloride, aluminium, magnesium oxide, methane, graphite, sodium, sodium "
            "fluoride and mercury.")
def ten(c):
    page(c, FULL, 1.45)
    rows = {r["formula"]: r for r in thirty()}
    for k, formula in enumerate(ORDER):
        x, y = 1.42 + 2.655 * (k % 5), 2.72 - 1.76 * (k // 5)
        c.rounded_rect(x - 1.24, y - 0.78, x + 1.24, y + 0.78, 0.08, color="#4B5563", width=0.9, fill=PAPER)
        words = rows[formula]["substance"].split()
        if words == ["sodium"]:
            words = ["sodium{}"]          # a label of its own: some languages have two names, one for the metal and one for its salts
        c.text((x, y + 0.4 if len(words) > 1 else y + 0.25), "$" + tex(formula) + "$", pos="center")
        for i, word in enumerate(words):
            c.text((x, (y - 0.08 if len(words) > 1 else y - 0.28) - 0.4 * i), r"\strut " + word, pos="center", size="footnotesize")
