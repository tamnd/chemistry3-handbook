"""T1, Chapter 4, Section 4. fig:rxb-too-little-air. Four methane with seven oxygen, one too few."""

from _t1 import arrow, page, words
from _t1_04 import BAD, card, same

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

H = 2.9
IN, OUT = {"CH4": 4, "O2": 7}, {"CO2": 2, "CO": 2, "H2O": 8}
same(IN, OUT)
assert 2 * IN["CH4"] - IN["O2"] == 1


@figure("t1-04-too-little-air", size=(FULL, H), kind="particles",
        alt="Left, four molecules of methane and seven of oxygen. An arrow. Right, two molecules of carbon dioxide, eight of water, and two of carbon monoxide, which stand in a frame of their own.")
def way(c):
    page(c, FULL, H)
    card(c, 0.15, 0.95, 5.3, 7.2)
    card(c, 6.9, 0.95, 13.3, 7.2)
    r = 0.25
    for k in range(4):
        pt.molecule(c, (0.95 + 1.18 * k, 6.1), "CH4", r=r)
    for k in range(7):
        pt.molecule(c, (0.95 + 1.18 * (k % 4), 4.3 - 1.6 * (k // 4)), "O2", r=r, turn=20 * (k % 3))
    arrow(c, [(5.5, 4.1), (6.7, 4.1)], width=1.6)
    for k in range(8):
        pt.molecule(c, (7.7 + 1.12 * (k % 4), 6.3 - 1.3 * (k // 4)), "H2O", r=r)
    for k in range(2):
        pt.molecule(c, (8.0 + 1.9 * k, 3.6), "CO2", r=r)
    c.rounded_rect(7.3, 1.35, 10.6, 2.6, 0.12, color=BAD, width=1.6)
    for k in range(2):
        pt.molecule(c, (8.1 + 1.7 * k, 2.0), "CO", r=r)
    words(c, 12.35, 5.65, "water")
    words(c, 12.1, 3.6, ["carbon", "dioxide"])
    words(c, 12.1, 2.0, ["carbon", "monoxide"], colour=BAD)
    words(c, 2.7, 0.45, "one oxygen molecule too few", colour="mutedtext")
    words(c, 10.1, 0.45, "not to scale", colour="mutedtext")
