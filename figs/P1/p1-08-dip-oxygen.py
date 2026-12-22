"""P1, Chapter 8, fig:pul-dip-oxygen. The three 2p boxes of N and O, and the prices from B to Ne in two lines."""

from _p1_08 import FIRST, LEFT, PUSH, ROW

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

HALF, REST = ("B", "C", "N"), ("O", "F", "Ne")
STEP = (FIRST["N"] - FIRST["B"]) / 2
AHEAD = {s: FIRST["N"] + STEP * (i + 1) for i, s in enumerate(REST)}
assert round(STEP, 1) == 3.1 and [round(AHEAD[s] - FIRST[s], 1) for s in REST] == [4.0, 3.3, 2.3]


@figure("p1-08-dip-oxygen", size=(FULL, 3.0), kind="graph",
        alt="Left: the three 2p boxes of nitrogen with one electron each, and of oxygen with a pair in the first box. Right: "
            "the first ionization energy from boron to neon. Boron, carbon and nitrogen lie on a line that climbs by 3.1 "
            "electronvolts a step. Oxygen, fluorine and neon climb too, but they lie 2 to 4 electronvolts below that line.")
def dip_oxygen(c):
    for y, name, boxes in ((3.6, "N", ((1,), (1,), (1,))), (1.2, "O", ((1, -1), (1,), (1,)))):
        c.text((0.0, y + 0.42), "nitrogen" if name == "N" else "oxygen", pos="right")
        for i, spins in enumerate(boxes):
            x = 0.55 + 0.9 * i
            c.polygon([(x - 0.4, y - 0.95), (x + 0.4, y - 0.95), (x + 0.4, y - 0.1), (x - 0.4, y - 0.1)], width=0.8)
            for j, s in enumerate(spins):
                px = x + (0.17 * (2 * j - 1) if len(spins) == 2 else 0)
                ends = ((px, y - 0.83), (px, y - 0.22))
                c.arrow(*(ends if s > 0 else ends[::-1]), color=PUSH if s < 0 else "ink", width=1.6 if s < 0 else 1.0)
        c.text((2.85, y - 0.52), "2p", pos="right")
    f = ph.Frame(c, (4.6, 10.4), (6, 25), box=(5.2, 0, 11.2, 4.7))
    names = (*HALF, *REST)
    f.axes("", r"E_\mathrm{i}", "", "eV", xticks=range(5, 11), yticks=(10, 15, 20, 25), grid=False,
           xticklabels=[rf"\mathrm{{{s}}}" for s in names])
    f.curve(((7, 8, 9, 10), (FIRST["N"], *(AHEAD[s] for s in REST))), color="muted", width=0.9, dash="dashed")
    f.curve(((5, 6, 7), [FIRST[s] for s in HALF]), color=LEFT, width=1.3)
    f.curve(((7, 8), (FIRST["N"], FIRST["O"])), color="muted", width=0.6)
    f.curve(((8, 9, 10), [FIRST[s] for s in REST]), color=PUSH, width=1.3)
    for s in names:
        c.point(f(ROW.index(s) + 1, FIRST[s]), color=LEFT if s in HALF else PUSH, r=2.4)
    c.arrow(f(8, AHEAD["O"] - 0.2), f(8, FIRST["O"] + 0.5), color=PUSH, width=0.9)
    c.text(f(5.75, 15.2), "a box each", pos="center", color=LEFT)
    c.text(f(9.4, 13.6), "one box shared", pos="center", color=PUSH)
