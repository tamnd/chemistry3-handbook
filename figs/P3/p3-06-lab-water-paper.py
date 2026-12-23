"""P3, Chapter 6, fig:gib-lab-water-paper. Two empty grids for the volume of water at two pressures."""

from _p3_06 import BIG, HEAT, WORK, page, ph, say

from chb.figlib import BACK, FULL, figure

H = 3.55


@figure("p3-06-lab-water-paper", size=(FULL, H), kind="drawing",
        alt="Two empty grids side by side for the volume of one mole of water against the temperature from 0 to 60 degrees Celsius. The left one, for 1 bar, runs from 18.00 to 18.30 cubic centimetres. The right one, "
            "for 100 bar, runs from 17.90 to 18.20. One square is 2 degrees wide and 0.01 cubic centimetres high in both.")
def paper(c):
    page(c, FULL, H)
    for x0, lo, words, col in ((1.2, 18.00, "1 bar", HEAT), (7.9, 17.90, "100 bar", WORK)):
        f = ph.Frame(c, (0, 60), (lo, lo + 0.30), box=(x0, 0.7, x0 + 4.5, 7.8))
        for k in range(31):
            c.segment(f(2 * k, lo), f(2 * k, lo + 0.30), color="light", width=0.8 if k % 5 == 0 else 0.35, layer=BACK)
            c.segment(f(0, lo + 0.01 * k), f(60, lo + 0.01 * k), color="light", width=0.8 if k % 5 == 0 else 0.35, layer=BACK)
        ys = [lo + 0.05 * k for k in range(7)]
        f.axes("t", "V", r"^\circ\mathrm{C}", r"\mathrm{cm^3}", xticks=(0, 10, 20, 30, 40, 50, 60), yticks=ys, yticklabels=[f"{y:.2f}" for y in ys], over=0.25, grid=False)
        say(c, x0 + 3.3, 8.05, words, col)
        assert x0 + 5.5 < BIG
