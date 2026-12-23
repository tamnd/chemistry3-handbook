"""S14, Chapter 12, fig:des-three-that-cheat. Three substances that break a rule, and the test that shows it."""

from _s14_12 import page, table

from chb.figlib import FULL, figure


def lines(*words):
    def draw(c, x, y):
        for k, t in enumerate(words):
            c.text((x, y + 0.2 * (len(words) - 1) - 0.4 * k), r"\strut " + t, pos="center", size="footnotesize")
    return draw


@figure("s14-12-three-that-cheat", size=(FULL, 1.75), kind="drawing",
        alt="A table with three rows. Aluminium chloride: the rule says ions, but the solid goes to gas at 180 degrees and the melt hardly conducts, so the melt and the gas are "
            "molecules. Tin chloride: the rule says ions, but it is a liquid that boils at 114. Gallium: the rule says melts late, but it melts at 30.")
def cheat(c):
    page(c, FULL, 1.75)
    rows = [[r"$\mathrm{AlCl_3}$", lines("metal and", "non-metal: ions"), lines("goes to gas at 180 °C,", "the melt hardly conducts"), lines("molecules in melt and gas,", "layers in the solid")],
            [r"$\mathrm{SnCl_4}$", lines("metal and", "non-metal: ions"), lines("a liquid in your room,", "boils at 114 °C"), lines("molecules")],
            [r"$\mathrm{Ga}$", lines("a metal", "melts late"), lines("melts at 30 °C,", "in a warm hand"), lines("a metal: the solid", "conducts")]]
    table(c, 0.1, 4.3, [1.6, 3.2, 4.2, 4.26], rows, ["", "the rule says", "the test says", "so it is"], 1.18, 0.55)
