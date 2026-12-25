"""P5, Chapter 3, fig:rgd-check-shape. Three spectra for the check question: hydrogen cyanide, water, ammonia."""

from _p5_03 import FULL, Frame, base, comb, figure, page, say, says
from _p5_03_lines import H2O, HCN, NH3

H = 2.95


@figure("p5-03-check-shape-from-comb", size=(FULL, H), kind="spectrum",
        alt="Three spectra from 0 to 100 waves in a centimetre. K is an even comb with about thirty close teeth. L has some twenty lines of different height without order. M has a few wide groups at 19, 40, 60, 79 and 98, and each group consists of several lines.")
def draw(c):
    page(c, FULL, H)
    for k, (name, lines) in enumerate((("K", HCN), ("L", H2O), ("M", NH3))):
        y = 5.4 - 2.15 * k
        near = [(p, s) for p, s in lines if p < 100]
        most = max(s for _, s in near)
        f = Frame(c, (0, 100), (0, 1), (1.4, y, 12.7, y + 1.5))
        base(c, f, "place, cm⁻¹" if k == 2 else "", range(0, 101, 20), numbers=k == 2)
        comb(c, f, [(p, s / most) for p, s in near], width=1.5)
        say(c, 0.4, y + 0.75, name, size="large")
    says(c, 1.4, 0.35, "computed from measured lines", pos="right")
