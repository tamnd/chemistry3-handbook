"""P4, Chapter 5, fig:war-below-zero. The recommended constant of 2 NO + O2, 3.3e-39 exp(530 K/T) cm6/s, from 270 to 600 K."""

from _p4_05 import COLD, LINE, WARM, WIDE, frame, math, page, text

from chb.figlib import figure

H = 2.7
k = lambda t: 3.3 * math.exp(530 / t)                      # noqa: E731, in 1e-39 cm6/s
assert [f"{k(t):.1f}" for t in (270, 600)] == ["23.5", "8.0"] and f"{k(308.15) / k(298.15):.2f}" == "0.94"


@figure("p4-05-below-zero", size=(WIDE, H), kind="graph",
        alt="The constant against the temperature from 270 to 600 kelvin. It falls from 23.5 to 8.0, in units of 10 to the minus 39 centimetres to the sixth per second.")
def below(c):
    page(c, WIDE, H)
    f = frame(c, (250, 620), (0, 25), (1.0, 0.95, 8.7, 5.8))
    f.axes("T", "k", "K", r"10^{-39}\ \mathrm{cm^6\,s^{-1}}", xticks=(300, 400, 500, 600), yticks=(0, 5, 10, 15, 20, 25), over=0.25)
    f.curve(k, 270, 600, color=LINE, width=1.8)
    for t, col, pos in ((270, COLD, "right"), (600, WARM, "above")):
        c.circle(f(t, k(t)), 0.1, n=30, color=col, fill="white", width=1.2)
        text(c, *f(t if t < 300 else 575, k(t)), f"{k(t):.1f} at {t} K", col, pos, gap=8 if t < 300 else 14)
