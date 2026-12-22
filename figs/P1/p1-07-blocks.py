"""P1, Chapter 7, fig:per-blocks. The table with the four blocks: the colour names the subshell that takes the last electron."""

from _p1_07 import BLOCK, block

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el

PALE = {k: "#" + "".join(f"{round(255 - 0.28 * (255 - int(v[i:i + 2], 16))):02X}" for i in (1, 3, 5)) for k, v in BLOCK.items()}


@figure("p1-07-blocks", size=(FULL, 3.2), kind="periodic-table",
        alt="The periodic table in four colours. Two columns at the left and helium are the s block. Six columns at the right are "
            "the p block. Ten columns in the middle are the d block. The elements 57 to 70 and 89 to 102 below are the f block.")
def blocks(c):
    kind = {s: block(el.element(s).number) for s in el.SYMBOLS}
    count = {k: sum(v == k for v in kind.values()) for k in "spdf"}
    assert count == {"s": 14, "p": 36, "d": 40, "f": 28} and kind["Lu"] == "d" and kind["La"] == "f"
    ch.ptable(c, colours={s: PALE[k] for s, k in kind.items()})
    for i, (k, n) in enumerate({"s": 2, "p": 6, "d": 10, "f": 14}.items()):
        x, y = 3.2 + 4.3 * (i % 2), -1.1 - 0.8 * (i // 2)
        c.polygon([(x, y - 0.25), (x + 0.5, y - 0.25), (x + 0.5, y + 0.25), (x, y + 0.25)], fill=PALE[k], color=BLOCK[k], width=0.9)
        c.text((x + 0.65, y), f"{k}: {n} places", pos="right")
