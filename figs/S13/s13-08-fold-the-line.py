"""S13, Chapter 8, fig:men-fold-the-line. The same sixteen slips in rows of 6, of 7 and of 8. The moving figure is
interactive/fold-the-line."""

from _s13 import page
from _s13_08 import FAMILY, LINE, no, slip, yes

from chb.figlib import FULL, figure

W, H = 0.84, 1.0


@figure("s13-08-fold-the-line", size=(FULL, 2.95), kind="drawing",
        alt="Sixteen slips from lithium to calcium in three arrangements. Each slip has a number, the oxygen for two atoms. In rows of 6 "
            "and in rows of 8 the numbers in a column are different. In rows of 7 the columns have equal numbers: lithium, sodium and "
            "potassium 1, beryllium, magnesium and calcium 2, and so on.")
def fold(c):
    page(c, FULL, 2.95)
    for n, x0, y0 in ((6, 0.2, 6.55), (7, 7.2, 6.55), (8, 0.2, 2.2)):
        good = n == 7
        for k, s in enumerate(LINE):
            step = FAMILY[s] if s not in "OF" else 0
            slip(c, x0 + W * (k % n), y0 - H * (k // n + 1), s, low=str(step) if step else r"\text{--}", w=W - 0.07, h=H - 0.08, family=step or None)
        c.text((x0, y0 + 0.32), rf"\textbf{{{n} in a row}}", pos="right", gap=0)
        (yes if good else no)(c, x0 + 2.6, y0 + 0.32)
    c.text((7.5, 1.7), "The number is the oxygen", pos="right", gap=0, size="footnotesize")
    c.text((7.5, 1.2), "for two atoms of the element.", pos="right", gap=0, size="footnotesize")
    c.text((7.5, 0.6), "Equal numbers have one colour.", pos="right", gap=0, size="footnotesize")
