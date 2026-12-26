"""S15, Chapter 9, fig:mlr-plus-and-minus. The plus charges and the minus charges of the label as two bars."""

from _s15 import page
from _s15_09 import LABEL, MMOL, words

from chb.figlib import FULL, figure, tint

CHARGE = {k: abs(q) * MMOL[k] for k, _, _, _, _, q in LABEL}
SIGN = {k: s for k, s, *_ in LABEL}
UP, DOWN = ["Ca", "Mg", "Na", "K"], ["HCO3", "SO4", "Cl"]
SUMS = [sum(CHARGE[k] for k in side) for side in (UP, DOWN)]
assert [f"{s:.2f}" for s in SUMS] == ["5.58", "5.56"]


@figure("s15-09-plus-and-minus", size=(FULL, 2.1), kind="graph",
        alt="Two bars of nearly the same length, in mmol of charge. Plus: " + ", ".join(f"{k} {CHARGE[k]:.2f}" for k in UP) + ", together 5.58. Minus: "
            + ", ".join(f"{k} {CHARGE[k]:.2f}" for k in DOWN) + ", together 5.56.")
def f(c):
    page(c, FULL, 2.1)
    k = 12.4 / 5.6
    for y, side, name, total, colour in ((3.1, UP, "plus charge", SUMS[0], "#B45309"), (0.6, DOWN, "minus charge", SUMS[1], "#1D4ED8")):
        words(c, 0.45, y + 1.3, f"{name}: {total:.2f} mmol together", pos="right", gap=0)
        x = 0.45
        for i, key in enumerate(side):
            w = k * CHARGE[key]
            c.path([(x, y), (x + w, y), (x + w, y + 0.95), (x, y + 0.95)], closed=True, width=0.9, fill=tint(colour, 0.6 + 0.12 * i))
            if w > 1:
                c.label((x + w / 2, y + 0.66), SIGN[key], pos="center")
                words(c, x + w / 2, y + 0.27, f"{CHARGE[key]:.2f}")
            else:
                c.label((x + w / 2, y + 1.3), rf"{SIGN[key]}\ {CHARGE[key]:.2f}", pos="center")
            x += w
