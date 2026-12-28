"""Q2, Chapter 10, fig:irn-check-lines. Three rows of computed lines without names: methanol, formaldehyde, ethane."""

from _q2_10 import FULL, Strip, lines, page, words

from chb.figlib import figure


ROWS = (("A", "methanol"), ("B", "formaldehyde"), ("C", "ethane"))


@figure("q2-10-check-which-lines", size=(FULL, 3.2), kind="spectrum",
        alt="Three rows of thin lines from 3900 to 600 wavenumbers. Row A has one line above 3700, a group near 3000 and a tall one below 1100. Row B has six "
            "lines, a tall one near 1850 and two near 2950. Row C has a group near 3050 and small lines near 1520 and 820.")
def fig(c):
    page(c, FULL, 3.2)
    for i, (letter, name) in enumerate(ROWS):
        y = 5.75 - 2.25 * i
        which = lines(name)
        s = Strip(c, 1.2, 13.2, y, 1.75, left=3900, right=600, top=1.04 * max(v for _, v in which))
        s.axis(ticks=(3500, 3000, 2500, 2000, 1500, 1000), labels=i == 2, name="computed wave / cm$^{-1}$" if i == 2 else "")
        s.sticks(which, least=0.035)
        words(c, 0.6, y + 0.8, letter)
