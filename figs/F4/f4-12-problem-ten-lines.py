"""F4, Chapter 12, fig:smi-problem-lines. Ten lines with ten empty frames."""

from _f4_12 import MARK
from _f4_12_problems import TEN, code, page

from chb import molecule as mole
from chb.figlib import FULL, figure


@figure("f4-12-problem-ten-lines", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Ten lines from (a) to (j), each beside an empty frame: C C C O; C C (C) C; C C C (=O) C; N C C (=O) O; C1 C C C C1; O C (=O) C C (O) C (=O) O; O c1 c c c c c1 C (=O) O; "
            "C C (C) C C O C (C) =O; O C c1 c c c c c1; and C [C@H] (O) C (=O) O.")
def ten(c):
    page(c, FULL, 2.7)
    for k, (key, (words, _, formula, _)) in enumerate(TEN.items()):
        assert mole.read(words).formula == formula
        x, y = 0.15 + 6.85 * (k // 5), 6.15 - 1.34 * (k % 5)
        c.label((x, y), rf"\strut ({key})", pos="right", math=False, gap=0, color=MARK)
        code(c, x + 0.6, y, words)
        c.rounded_rect(x + 4.1, y - 0.6, x + 6.45, y + 0.6, 0.08, fill="white", color="muted", width=0.9)
