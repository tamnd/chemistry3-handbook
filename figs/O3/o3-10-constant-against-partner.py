"""O3, Chapter 10, fig:may-kobs. Five runs of the paper of 2012 and the line through them."""

from _o3_10 import GREY, IN, dots, fit, page, plot, points, spot, words

from chb.figlib import FULL, figure

H = 2.8


@figure("o3-10-constant-against-partner", size=(FULL, H), kind="graph",
        alt="Five points on a rising line that starts at zero. At 0.010 mol/L of the partner the constant is 5.4 per second, at 0.030 mol/L it is 15.7 per second. The slope is "
            "522 L/(mol s).")
def runs(c):
    page(c, FULL, H)
    f = plot(c, (1.3, 1.25, 11.2, 6.0), (0, 0.035), (0, 20), (0, 0.01, 0.02, 0.03), (0, 5, 10, 15, 20), "partner, in mol/L", r"$k_\mathrm{obs}$ in $\mathrm{s^{-1}}$",
             xlabels=("0", "0.010", "0.020", "0.030"))
    pts = points("five runs")
    b, e, a, _ = fit(pts)
    f.curve(lambda x: a + b * x, 0, 0.034, color=IN, width=1.4)
    dots(c, f, pts)
    p, q = spot(f, 0.0125, a + b * 0.0125), spot(f, 0.0275, a + b * 0.0275)
    c.segment(p, (q[0], p[1]), color=GREY, width=0.8, dash="dashed")
    c.segment((q[0], p[1]), q, color=GREY, width=0.8, dash="dashed")
    words(c, q[0] + 0.15, (p[1] + q[1]) / 2, f"slope ${b:.0f} \\pm {e:.0f}$", GREY, "right")
    words(c, q[0] + 0.15, (p[1] + q[1]) / 2 - 0.45, "L/(mol s)", GREY, "right")
