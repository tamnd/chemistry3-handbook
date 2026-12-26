"""I2, Chapter 6, fig:spn-check-heavier. Four tubes for the check question."""

from _i2_06 import page, panel, say, tube
from chb.figlib import FULL, figure

CARDS = (("A", r"\mathrm{ZnSO_4 \cdot 7H_2O}", "Zn(II), 10 d electrons"), ("B", r"\mathrm{KCr(SO_4)_2 \cdot 12H_2O}", "Cr(III), 3 d electrons"), ("C", r"\mathrm{[Co(NH_3)_6]Cl_3}", "Co(III), 6 d electrons"),
         ("D", r"\mathrm{CuSO_4 \cdot 5H_2O}", "Cu(II), 9 d electrons"))


@figure("i2-06-check-heavier-or-lighter", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Four tubes with letters. A: zinc sulfate with seven water, zinc(II), 10 d electrons. B: potassium chromium alum, chromium(III), 3 d electrons. C: hexaamminecobalt(III) chloride, 6 d electrons. "
            "D: copper(II) sulfate with five water, 9 d electrons.")
def check_heavier_or_lighter(c):
    page(c, FULL, 1.75)
    for k, (letter, words, more) in enumerate(CARDS):
        x = 1.75 + 3.33 * k
        panel(c, x - 1.58, 0.1, x + 1.58, 4.35)
        tube(c, x + 0.35, 1.55, 4.1, 0.55, ("#E2E8F0", "#7E5A9B", "#E0A030", "#3B82F6")[k])
        say(c, x - 0.85, 3.3, letter, bold=True)
        c.label((x, 1.15), words, pos="center", gap=0, size="footnotesize")
        say(c, x, 0.55, more, small=True, hue="muted")
