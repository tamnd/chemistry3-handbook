"""F2, Chapter 5, fig:mak-label. The label of the 250 mL of the chapter, with what each line is for. The person is not a real one."""

from _f2_05 import GOOD, STEEL
from _f2_label import card, left

from chb.figlib import FULL, figure

LINES = [("Sodium chloride in water", "large", "what it is"), ("$\\mathrm{NaCl}$, 58.44 g/mol", "normalsize", "from which bottle the solid came"),
         ("0.150 mol/L at 20 °C", "large", "how strong, and at which temperature"), ("made on 14 March 2026", "normalsize", "how old it is"),
         ("by Ana Lim, bench 4", "normalsize", "whom to ask"), ("no hazard statement", "normalsize", "what it can do to you"), ("use before 14 June 2026", "normalsize", "when it has to go")]


@figure("f2-05-label-of-a-solution", size=(FULL, 2.9), kind="drawing",
        alt="A label with seven lines, and beside each line what it is for. Sodium chloride in water: what it is. NaCl, 58.44 grams per mole: from which bottle the solid came. "
            "0.150 moles per litre at 20 degrees: how strong. Made on 14 March 2026: how old. By Ana Lim, bench 4: whom to ask. No hazard statement: what it can do to you. "
            "Use before 14 June 2026: when it has to go.")
def label(c):
    c.view(0, 14.0, 0, 7.0)
    card(c, 0.2, 0.2, 6.6, 6.8, color=STEEL, width=1.1)
    for i, (words, size, why) in enumerate(LINES):
        y = 6.2 - 0.9 * i
        left(c, 0.6, y, words, size=size)
        c.segment((6.75, y), (7.5, y), color=GOOD, width=0.8)
        left(c, 7.65, y, why, size="normalsize", color=GOOD)
