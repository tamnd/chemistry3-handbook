"""S15, Chapter 11, fig:bur-predict-two-glasses. Two acids with the same volume and the same concentration."""

from _s15 import page
from _s15_11 import MARK, drop, glass, words

from chb.figlib import FULL, figure


@figure("s15-11-predict-two-glasses", size=(FULL, 2.1), kind="drawing",
        alt="Two glasses with the same level of a clear liquid. One is marked HCl, the other H2SO4. Under both stands 20 mL, 0.10 mol/L. Over each glass is a drop of NaOH and a question mark.")
def f(c):
    page(c, FULL, 2.1)
    for x, name in ((3.6, r"\mathrm{HCl}"), (9.9, r"\mathrm{H_2SO_4}")):
        glass(c, x, 0.85, 3.4, 2.6, 1.7)
        c.label((x, 1.7), name, pos="center", size="Large")
        drop(c, x, 3.95, 0.17)
        c.text((x + 0.35, 4.05), "NaOH, how much?", pos="right", color=MARK, gap=1)
        words(c, x, 0.4, "20 mL, 0.10 mol/L")
