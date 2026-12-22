"""P2, Chapter 5, fig:far-halving. Six steps of the halving method for K = 55, with 1 mol H2 and 2 mol I2."""

from _p2_05 import BACKWARD, K_HI, STEPS, X_ODD

from chb.figlib import FULL, figure, tint


@figure("p2-05-halving", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Six bars below each other over the extent from 0 to 1 mole. Each bar is half as long as the one above and holds the "
            "answer 0.94. The middles are 0.5, 0.75, 0.875, 0.9375, 0.9688 and 0.9531, with quotients 1.3, 7.2, 21.8, 52.9, 116.5 "
            "and 74.0.")
def halving(c):
    low, high = 0.0, 1.0
    c.view(-0.02, 1.36, -6.0, 1.0)
    for i, (x, q) in enumerate(STEPS[:6]):
        y = -i
        c.path([(low, y - 0.3), (high, y - 0.3), (high, y + 0.3), (low, y + 0.3)], closed=True, width=0.7, fill=tint("accent", 0.75))
        c.segment((x, y - 0.3), (x, y + 0.3), width=1.4)
        small = q < K_HI
        c.text((1.05, y), f"{q:.1f}", pos="right", gap=0)
        c.text((1.17, y), "too small" if small else "too large", pos="right", gap=0, color="accent" if small else BACKWARD)
        low, high = (x, high) if small else (low, x)
    c.segment((X_ODD, 0.5), (X_ODD, -5.5), color=BACKWARD, width=0.8, dash="dashed")
    c.label((1.05, 0.75), r"Q_\mathrm{r}", pos="right", gap=0)
    c.label((X_ODD, 0.5), "x", pos="above", gap=2, color=BACKWARD)
    c.path([(0, -5.55), (1, -5.55)], width=0.8)
    for v in (0, 0.25, 0.5, 0.75, 1):
        c.tick((v, -5.55), (0, 1), 4)
        c.text((v, -5.55), f"{v:g}", pos="below", gap=5)
