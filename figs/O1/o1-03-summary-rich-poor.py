"""O1, Chapter 3, fig:whe-summary. How to find rich and poor places, and how to use them for the strength of an acid."""

from _o1_03 import POOR, RICH, bar, molecules, page, paint, put, words
from _o1_ideas import INKS, box, link
from _o1_numbers import PKA

from chb.figlib import FULL, figure

COLOURS = "real"
H = 3.25
MOL = molecules.structure("structures/methanol.yaml")
FIND = [["draw the", "lone pairs"], ["greedy atoms:", "red, minus"], ["their neighbours:", "blue, plus"], ["lines C=C:", "a weak red"]]
HOLD = [("the atom", "S better than O", 9.99, 6.62, "phenol, benzenethiol"), ("the sharing", "two homes for one charge", PKA["ethanol"][0], 4.76, "ethanol, ethanoic acid"),
        ("the pull", "greedy atoms near", 4.76, 0.51, "ethanoic, trichloroethanoic acid"), ("the orbital", "more s, held better", 44, 25, "ethene, ethyne")]
assert PKA["ethene"][0] == 44 and PKA["ethyne"][0] == 25 and PKA["benzenethiol"][0] == 6.62


@figure("o1-03-summary-rich-poor", size=(FULL, H), kind="map",
        alt="Above, four boxes in a row with arrows: draw the lone pairs, colour greedy atoms red with a minus, colour their neighbours blue with a plus, and give lines C=C "
            "a weak red. Beside them methanol with a red spot on oxygen and blue spots on carbon and on the hydrogen of O-H. Below, the question which pair stays "
            "behind, with four holders and one pair of acids for each: the atom, 9.99 to 6.62; the sharing, 15.9 to 4.76; the pull, 4.76 to 0.51; the orbital, 44 to 25.")
def summary(c):
    page(c, FULL, H)
    words(c, 0.1, 7.8, "Find the places", "mutedtext", "right")
    last = None
    for k, t in enumerate(FIND):
        b = box(c, 1.25 + 2.62 * k, 6.7, 2.15 if k != 2 else 2.42, 1.15, t, (INKS[0], RICH, POOR, RICH)[k])
        if last:
            link(c, last, b)
        last = b
    d = put(c, lambda cc, p: molecules.lewis(cc, MOL, p, h=[2]), 10.5, 6.85)
    paint(c, d, {1: 0.4, 2: -1, 3: 1}, away={1: 270})
    c.segment((0.1, 5.5), (13.1, 5.5), color="light", width=0.8)
    words(c, 0.1, 5.05, "Use them for an acid: how well is the pair held that stays behind?", "mutedtext", "right")
    x0, one = 7.5, 0.092
    for k, (name, say, a, b, who) in enumerate(HOLD):
        y = 4.32 - 1.08 * k
        box(c, 1.35, y, 2.3, 0.75, name, INKS[0])
        words(c, 2.8, y, say, "ink", "right")
        bar(c, x0, x0 + one * a, y + 0.17, 0.26, "#64748B")
        bar(c, x0, x0 + one * b, y - 0.17, 0.26, INKS[0])
        words(c, x0 + one * a + 0.15, y, f"{a:g} to {b:g}", "ink", "right")
        words(c, x0, y - 0.53, who, "mutedtext", "right", size="footnotesize")
    words(c, 0.1, 0.35, r"bars: $\mathrm{p}K_\mathrm{a}$ before and after", "mutedtext", "right")
