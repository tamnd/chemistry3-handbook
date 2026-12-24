"""O2, Chapter 1, fig:mov-problem-find. Six molecules for a problem."""

from _o2 import page
from _o2_01 import mol, tag

from chb.figlib import FULL, figure

H = 2.9
ITEMS = ('aspirin', 'vanillin', '2-oxopropanoic-acid', 'benzoic-anhydride', 's-methyl-ethanethioate', 'pentan-2-one')


@figure("o2-01-problem-find-and-name", size=(FULL, H), aspect="auto", kind="structure",
        alt="Six skeletal formulas. A: aspirin, a benzene ring with a COOH group and beside it O-CO-CH3. B: vanillin, a benzene ring with CHO, OCH3 and OH. C: pyruvic acid. D: benzoic anhydride, two benzene rings joined by CO-O-CO. E: S-methyl ethanethioate. F: pentan-2-one.")
def items(c):
    page(c, FULL, H)
    for k, name in enumerate(ITEMS):
        x, y = 2.275 + 4.45 * (k % 3), 2.54 * H - 1.825 - 3.65 * (k // 3)
        mol(c, name, x, y - 0.1, 0.56 if k == 3 else 0.68)
        tag(c, "ABCDEF"[k], x - 2.025, y + 1.525)
