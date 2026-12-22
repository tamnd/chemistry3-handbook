"""F4, Chapter 12, fig:smi-problem-same. Twelve lines for a few molecules with the formula C4H10O."""

from _f4_12 import MARK
from _f4_12_problems import SAME, code, page

from chb import molecule as mole
from chb.figlib import FULL, figure

LINES = {n: words for _, _, some in SAME.values() for n, words in some.items()}


@figure("f4-12-problem-same-molecule-lines", size=(FULL, 1.55), aspect="auto", kind="drawing",
        alt="Twelve numbered lines: 1 CCCCO, 2 C(CCO)C, 3 OCC(C)C, 4 CC(C)(C)O, 5 CCC(C)O, 6 CCOCC, 7 C(C)(CO)C, 8 OC(C)CC, 9 C(C)OCC, 10 OC(C)(C)C, 11 C(O)CCC, 12 CC(CC)O.")
def same(c):
    page(c, FULL, 1.55)
    assert sorted(LINES) == list(range(1, 13))
    for n, words in LINES.items():
        assert mole.read(words).formula == "C4H10O"
        x, y = 0.1 + 3.36 * ((n - 1) % 4), 3.25 - 1.28 * ((n - 1) // 4)
        c.rounded_rect(x, y - 0.45, x + 3.15, y + 0.45, 0.08, fill="white", color="muted", width=0.9)
        c.text((x + 0.35, y), rf"\strut {n}", color=MARK)
        code(c, x + 0.72, y, words)
