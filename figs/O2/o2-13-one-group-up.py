"""O2, Chapter 13, fig:sug-one-up. Four chairs: β-glucose, β-mannose, β-galactose, and α-glucose. The upright group is brown."""

from _o2_13 import Chair, page, panel, say

from chb.figlib import FULL, figure

H = 2.95
FOUR = (("glc", "b", "β-glucose"), ("man", "b", "β-mannose"), ("gal", "b", "β-galactose"), ("glc", "a", "α-glucose"))


@figure("o2-13-one-group-up", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four chairs in two rows. β-Glucose: all groups point outward. β-Mannose: the OH of carbon 2 stands up, in brown. β-Galactose: the OH of carbon 4 stands up. α-Glucose: the OH of carbon 1 hangs down.")
def one_up(c):
    page(c, FULL, H)
    for n, (sugar, form, words) in enumerate(FOUR):
        x, y = 3.4 + 6.65 * (n % 2), 5.75 - 3.72 * (n // 2)
        panel(c, x - 3.25, y - 1.95, x + 3.25, y + 1.65)
        Chair(c, x, y + 0.05, sugar, form, 1.1, upright=True)
        say(c, x, y - 1.63, words)
