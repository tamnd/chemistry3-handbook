"""B2, Chapter 4, fig:nad-follow. The absorbance of NADH falls, and from it follows the amount that has reacted."""

from _b2_04 import ELECTRON, EPS, GIBBS, GREY, Plot, np, page
from chb.figlib import FULL, figure

H = 2.6


@figure("b2-04-follow-the-line", size=(FULL, H), kind="graph",
        alt="Two graphs over the same ten minutes. Left, the absorbance at 340 nanometres is flat at 0.62, then falls after the enzyme is added at "
            "one minute, quickly at first, and ends near zero. Right, the amount that has reacted starts at zero and rises to 0.10 millimoles per "
            "litre. Half of the way is marked in both, at 0.31 and at 0.05.")
def draw(c):
    page(c, FULL, H)
    t = np.linspace(0, 10, 120)
    left = np.where(t < 1, 1.0, np.exp(-(t - 1) / 2.0))
    half = 1 + 2.0 * np.log(2)
    a0 = EPS * 1e-4
    p = Plot(c, (1.35, 1.15, 6.1, 5.4), (0, 10), (0, 0.7))
    p.axes(range(0, 11, 2), (0, 0.2, 0.4, 0.6), "time in minutes", "absorbance at 340 nm")
    p.points(t, a0 * left, ELECTRON, 1.9)
    p.level(a0 / 2, 0, half, GREY, 0.8)
    p.upright(half, 0, a0 / 2, GREY, 0.8)
    p.text(3.2, 0.35, "0.31: half", "mutedtext", "right")
    p.text(1.3, 0.655, "enzyme added", "mutedtext", "right")
    q = Plot(c, (8.2, 1.15, 12.95, 5.4), (0, 10), (0, 0.113))
    q.axes(range(0, 11, 2), (0, 0.05, 0.10), "time in minutes", "reacted, in mmol/L", fy="{:.2f}")
    q.points(t, 0.1 * (1 - left), GIBBS, 1.9)
    q.level(0.05, 0, half, GREY, 0.8)
    q.upright(half, 0, 0.05, GREY, 0.8)
    q.text(3.2, 0.046, "0.05: half", "mutedtext", "right")
