"""P5, Chapter 7, fig:ram-check-find. A green lamp and three places for the new line of oxygen."""

from _p5 import SHAKE, STRUT, page
from _p5_07 import GREEN, O2, Axis, comes_out

from chb.figlib import figure

PLACES = {"A": comes_out(GREEN, -O2), "B": comes_out(GREEN, O2), "C": GREEN + O2 / 10}
assert [round(p, 1) for p in PLACES.values()] == [491.3, 580.0, 687.6]


@figure("p5-07-check-find-the-line", size=(5.3, 1.55), kind="graph",
        alt="A scale from 470 to 700 nanometres. A thick line stands at 532, the lamp. Dashed lines with letters stand at 491, A, at 580, B, and at 688, C.")
def find(c):
    page(c, 5.3, 1.55)
    a = Axis(c, 0.7, 12.9, 470, 700, 1.2)
    c.segment((a(GREEN), 1.2), (a(GREEN), 3.0), width=3.4)
    c.text((a(GREEN), 3.03), STRUT + "lamp, 532", pos="above", size="small", gap=0)
    for name, p in PLACES.items():
        c.segment((a(p), 1.2), (a(p), 2.6), color=SHAKE, width=1.3, dash="dashed")
        c.text((a(p), 2.65), STRUT + name, pos="above", color=SHAKE, gap=0)
    a.draw((480, 500, 520, 540, 560, 580, 600, 620, 640, 660, 680, 700), "wavelength in nm")
