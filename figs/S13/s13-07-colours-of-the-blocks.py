"""S13, Chapter 7, fig:roo-colours-of-the-blocks. The four blocks of the table."""

from _s13_07 import ROOMS, SUB

from chb.figlib import FULL, elements, figure, style
from chb.figlib.ptable import group, ptable


def block(s):
    z, g = elements.element(s).number, group(s)
    if s == "He" or g in (1, 2):
        return "s"
    if g is None:
        return "d" if s in ("Lu", "Lr") else "f"
    return "p" if g > 12 else "d"


@figure("s13-07-colours-of-the-blocks", size=(FULL, 3.0), kind="periodic-table",
        alt="The periodic table in four colours. Groups 1 and 2 and helium are the s block, two columns wide. Groups 13 to 18 are the p block, six "
            "wide. Groups 3 to 12 are the d block, ten wide. The two rows below the table are the f block, fourteen wide.")
def blocks(c):
    kinds = {s: block(s) for s in elements.SYMBOLS}
    counts = {k: sum(v == k for v in kinds.values()) for k in "spdf"}
    assert counts == {"s": 14, "p": 36, "d": 40, "f": 28}, counts
    ptable(c, colours={s: "#" + style.tint(SUB[k].lstrip("#"), 0.72) for s, k in kinds.items()})
    for k, x, y in (("s", 3.7, -1.0), ("p", 15.0, -0.68), ("d", 7.5, -2.4), ("f", 10.0, -10.4)):
        c.label((x, y), rf"\textbf{{{k}}}\quad 2\times{ROOMS[k]}={2 * ROOMS[k]}", pos="center", color=SUB[k])
