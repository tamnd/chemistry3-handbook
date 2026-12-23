"""A2, Chapter 6, fig:cnm-alcohols. The eight alcohols C5H12O and the four lines of one of them (the list of 2-methylbutan-2-ol, PubChem)."""

from _a2 import page
from _a2_06 import draw, even, tags, words

from chb.figlib import FULL, figure

H = 3.6
EIGHT = ("pentan-1-ol", "pentan-2-ol", "pentan-3-ol", "2-methylbutan-1-ol", "2-methylbutan-2-ol", "3-methylbutan-1-ol", "3-methylbutan-2-ol", "2-2-dimethylpropan-1-ol")
LINES = (71.11, 36.46, 28.67, 8.68)


@figure("a2-06-problem-c5h12o", size=(FULL, H), aspect="auto", kind="structure",
        alt="Eight skeletal formulas with their names: pentan-1-ol, pentan-2-ol, pentan-3-ol, 2-methylbutan-1-ol, 2-methylbutan-2-ol, 3-methylbutan-1-ol, 3-methylbutan-2-ol and "
            "2,2-dimethylpropan-1-ol. Below them four lines of one height at 71.11, 36.46, 28.67 and 8.68 ppm.")
def alcohols(c):
    page(c, FULL, H)
    for k, record in enumerate(EIGHT):
        x, y = (1.7, 4.8, 7.95, 11.3)[k % 4], 7.6 - 2.35 * (k // 4)
        d = draw(c, record, x, y, 0.55)
        assert d.mol.formula.replace("_", "") == "C5H12O", d.mol.formula
        words(c, x, y - 1.05, record.replace("2-2-", "2,2-"))
    s = even(c, (0.4, 13.06, 1.25, 2.6), LINES, 0.85, ticks=(80, 60, 40, 20, 0), left=85, mark=False)
    tags(s, LINES, 0.85, [f"{v:.2f}" for v in LINES], up=0.6)
