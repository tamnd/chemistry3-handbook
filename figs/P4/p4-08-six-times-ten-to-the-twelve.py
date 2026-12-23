"""P4, Chapter 8, fig:pas-six-times-ten. The number k_B T/h against the temperature."""

from _p4_08 import FULL, INK, PASS, WAY, frame, often, page, text

from chb.figlib import figure

W, H = 0.85 * FULL, 2.6
assert (f"{often(298.15) / 1e12:.2f}", f"{often(1000) / 1e12:.1f}", f"{often(77) / 1e12:.1f}") == ("6.21", "20.8", "1.6")


@figure("p4-08-six-times-ten-to-the-twelve", size=(W, H), kind="graph",
        alt="The number k T over h against the temperature from 0 to 1500 kelvin. A straight line through zero. Marked points: 1.6 at 77 kelvin, 6.2 at 298 kelvin and 20.8 at 1000 "
            "kelvin, each times ten to the twelve per second.")
def number(c):
    page(c, W, H)
    f = frame(c, (0, 1500), (0, 32), (1.0, 0.95, 9.4, 5.85))
    f.axes("T", r"k_\mathrm{B}T/h", r"\mathrm{K}", r"10^{12}\,\mathrm{s^{-1}}", xticks=(0, 300, 600, 900, 1200, 1500), yticks=(0, 10, 20, 30), over=0.3)
    f.curve(lambda t: often(t) / 1e12, 0, 1500, color=WAY, width=1.8)
    for t, words in ((77, "liquid nitrogen, 77 K: 1.6"), (298.15, r"25\,°C: 6.2"), (1000, "1000 K: 20.8")):
        p = f(t, often(t) / 1e12)
        c.circle(p, 0.09, n=30, color=PASS, fill=PASS)
        c.text(p, words, pos="right", gap=8, color=INK)
