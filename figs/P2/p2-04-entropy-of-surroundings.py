"""P2, Chapter 4, fig:why-entropy-of-surroundings. The heat of freezing as an area, temperature times entropy."""

from _p2_04 import DH_FUS, SURR, ZERO_C

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl

LOSS = DH_FUS / ZERO_C
assert f"{LOSS:.2f}" == "21.99"


@figure("p2-04-entropy-of-surroundings", size=(FULL, 2.6), panels=2, aspect="auto", share=True, kind="graph",
        alt="Two graphs of the temperature against the entropy, each with a rectangle of the same area, 6007 joules. In the "
            "freezer at 263 kelvin the rectangle is 22.83 joules per kelvin wide, more than the dashed line at 21.99. In the "
            "room at 298 kelvin it is 20.15 wide, less than the line.")
def surroundings(*panels):
    for c, t, where, want in zip(panels, (ZERO_C - 10, ZERO_C + 25), ("a freezer", "a room"), ("22.83", "20.15"), strict=True):
        w = DH_FUS / t
        assert f"{w:.2f}" == want
        pl.plot_frame(c, 0, 27, 0, 345, x="S", y="T", xunit="J/K", yunit="K", xticks=(0, 10, 20), yticks=(0, 100, 200, 300))
        c.polygon([(0, 0), (w, 0), (w, t), (0, t)], fill=tint(SURR, 0.6), color=SURR, width=0.9)
        c.path([(LOSS, 0), (LOSS, 325)], color="ink", width=1.0, dash="dashed")
        c.text((w / 2, t / 2), "6007 J", pos="center")
        c.text((1, t), f"{t:.0f} K", pos="above right", gap=2)
        c.caption = f"{where}: gain {want} J/K"
