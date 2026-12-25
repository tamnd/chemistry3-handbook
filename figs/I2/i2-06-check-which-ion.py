"""I2, Chapter 6, fig:spn-check-which-ion. Three salts with a moment and an empty board."""

from _i2_06 import MOMENTS, TWIN, page, panel, say
from chb.figlib import FULL, figure


@figure("i2-06-check-which-ion", size=(FULL, 1.7), aspect="auto", kind="drawing",
        alt="Three cards. A: moment 5.89. B: moment 3.76. C: moment 1.93. Under each number stand two blanks, one for the number of single electrons and one for the ion.")
def check_which_ion(c):
    page(c, FULL, 1.7)
    for k, salt in enumerate((TWIN["Mn"], "KCr(SO4)2.12H2O", "CuSO4.5H2O")):
        x0 = 0.1 + 4.5 * k
        panel(c, x0, 0.1, x0 + 4.25, 4.2)
        say(c, x0 + 0.35, 3.75, "ABC"[k], pos="right", bold=True)
        say(c, x0 + 2.12, 3.1, f"moment {MOMENTS[salt][-1]:.2f}", bold=True)
        for y, words in ((2.0, "single electrons:"), (1.0, "ion:")):
            say(c, x0 + 0.35, y, words, pos="right")
            c.segment((x0 + (2.95 if y > 1.5 else 1.1), y - 0.22), (x0 + 3.95, y - 0.22), color="muted", width=0.9)
