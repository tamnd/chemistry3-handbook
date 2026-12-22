"""P1, Chapter 7, fig:per-one-each-first. Carbon, nitrogen and oxygen: one electron in each room first, and what the other
arrangements of carbon cost."""

from _p1_07 import boxes, fill, hund

from chb.figlib import FULL, figure
from chb.figlib import elements as el

DOWN = ((0.5, False),)
HIGHER = (([1, DOWN, 0], 1.264), ([2, 0, 0], 2.684))        # carbon, NIST ASD: 1D2 and 1S0 above 3P0, in eV


@figure("p1-07-one-each-first", size=(FULL, 2.6), kind="drawing",
        alt="Left: carbon, nitrogen and oxygen in boxes. In 2p carbon has two single arrows up, nitrogen three, and oxygen one "
            "pair and two single arrows. Right: three arrangements of the two 2p electrons of carbon. Two arrows up in two "
            "boxes is the lowest. The states with opposite spins lie 1.26 eV and 2.68 eV higher.")
def one_each(c):
    for row, s in enumerate(("O", "N", "C")):
        y, x = 1.65 * row, 1.0
        c.label((0.75, y + 0.31), rf"_{{{el.element(s).number}}}\mathrm{{{s}}}", pos="left", gap=2)
        for name, n in fill(el.element(s).number).items():
            x = boxes(c, x, y, hund(name, n), name) + 0.3
        single = sum(v == 1 for v in hund("2p", fill(el.element(s).number)["2p"]))
        assert single == {"C": 2, "N": 3, "O": 2}[s]
        c.text((x + 0.05, y + 0.31), f"{single} unpaired", pos="right", size="small")
    x0 = 8.6
    c.text((x0 + 2.2, 4.6), "carbon, 2p: what it costs", pos="centre", size="small")
    c.arrow((x0, -0.3), (x0, 4.3), width=0.8)
    c.label((x0, 4.3), "E", pos="left", gap=3)
    for held, e in (([1, 1, 0], 0.0), *HIGHER):
        y = 1.2 * e
        c.segment((x0 - 0.1, y), (x0 + 0.45, y), width=1.8, color="#0F6868")
        boxes(c, x0 + 0.7, y - 0.05, held, u=0.6, colour="ink" if e == 0 else "#5B6470")
        c.text((x0 + 2.7, y + 0.25), f"{e:.2f} eV" if e else "lowest", pos="right", size="small")
    c.view(-0.4, 13.3, -0.75, 5.0)
