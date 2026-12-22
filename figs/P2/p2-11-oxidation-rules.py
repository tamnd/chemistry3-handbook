"""P2, Chapter 11, fig:ele-oxidation-rules. Four questions in order, with sulfuric acid as the example."""

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

RULES = (("Is it an element?", "each atom: 0", None),
         ("Is it an ion of one atom?", "its charge", None),
         ("F, group 1, group 2, H, O", "−1, +1, +2, +1, −2", "H: +1 each, O: −2 each"),
         ("What is left?", "all add to the charge", "S: 0 − 2(+1) − 4(−2) = +6"))
ch.conserved({"H2SO4": 1}, {"H2SO4": 1})
assert 0 - 2 * 1 - 4 * -2 == 6


@figure("p2-11-oxidation-rules", size=(FULL, 2.75), kind="story",
        alt="Four boxes from top to bottom with an arrow between each two. One: is it an element? Then each atom has "
            "zero. Two: is it an ion of one atom? Then the number is the charge. Three: in this order, "
            "fluorine has minus one, a metal of group 1 plus one, a metal of group 2 plus two, hydrogen plus one and "
            "oxygen minus two. Four: the atom that is left takes what makes the sum equal to "
            "the charge. Beside them the example of sulfuric acid gives plus six for sulfur.")
def rules(c):
    c.label((12.1, 0.95), "\\mathrm{H_2SO_4}", pos="center")
    for k, (ask, answer, example) in enumerate(RULES):
        y = -1.55 * k
        c.rounded_rect(0, y - 0.55, 9.0, y + 0.55, 0.15, color="muted", width=0.6, fill=tint("muted", 0.93))
        c.text((0.3, y), f"{k + 1}", pos="right", gap=0, color="muted")
        c.text((0.9, y), ask, pos="right", gap=0)
        c.text((8.7, y), answer, pos="left", gap=0)
        if k < 3:
            c.arrow((4.5, y - 0.6), (4.5, y - 0.97), color="muted")
        c.text((12.1, y), example or "no", color="ink" if example else "muted")
