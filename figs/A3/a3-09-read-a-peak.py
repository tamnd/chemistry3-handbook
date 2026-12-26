"""A3, Chapter 9, fig:clm-read-peak. Time, height, two widths, area and tail of one peak."""

from _a3_09 import DISTURB, FIRST, GREY, SECOND, hills, model, np, page, peak, plot, span, spot, words
from chb.figlib import FULL, figure

H = 3.5


@figure("a3-09-read-a-peak", size=(FULL, H), kind="graph",
        alt="A trace against the time. A small hump stands at 1.5 minutes, marked t zero. A large peak has its top at 5.0 minutes. Arrows show the "
            "retention time from zero to the top, the height, the width at half height, and the width at the foot between two straight lines along "
            "the flanks. The area is filled, and the late flank is marked as the tail.")
def draw(c):
    page(c, FULL, H)
    f = plot(c, (0.7, 1.35, 13.0, 8.2), (0, 7.5), (0, 1.22), range(8), x="time in minutes", y="signal")
    s, tail = 0.36, 0.13
    hills(c, f, (0, 7.5), [(1.5, 0.1, 0.16, 0, GREY), (5.0, s, 1.0, tail, FIRST)], k=0.75)
    t = np.linspace(3, 7.4, 8801)
    y = peak(t, 5.0, s, 1.0, tail)
    half = t[y > 0.5]
    g = np.gradient(y, t)
    feet = []
    for m in (g.argmax(), g.argmin()):
        feet.append(t[m] - y[m] / g[m])
        q = t[m] + (1.0 - y[m]) / g[m]
        c.segment(spot(f, feet[-1], 0), spot(f, q, 1.0), color=SECOND, width=1.0, dash="dashed")
    span(c, spot(f, half[0], 0.5), spot(f, half[-1], 0.5), "ink", 1.3)
    words(c, *spot(f, 5.02, 0.56), r"$w_{1/2}$")
    span(c, spot(f, feet[0], 0.05), spot(f, feet[1], 0.05), SECOND, 1.3)
    words(c, *spot(f, 5.0, 0.11), "$w$", SECOND)
    words(c, *spot(f, 5.02, 0.3), "area", FIRST)
    span(c, spot(f, 0, 1.1), spot(f, 5.0, 1.1), "ink", 1.3)
    words(c, *spot(f, 2.6, 1.155), r"$t_\mathrm{R}$, from the start to the top")
    c.segment(spot(f, 5.0, 1.0), spot(f, 5.0, 1.13), color=GREY, width=0.7, dash="dashed")
    span(c, spot(f, 0, 0.24), spot(f, 1.5, 0.24), GREY, 1.1)
    words(c, *spot(f, 0.75, 0.3), "$t_0$", "mutedtext")
    words(c, *spot(f, 1.75, 0.13), "never waited", "mutedtext", "right")
    span(c, spot(f, 6.75, 0), spot(f, 6.75, 1.0), "ink", 1.1)
    c.segment(spot(f, 5.0, 1.0), spot(f, 6.85, 1.0), color=GREY, width=0.7, dash="dashed")
    words(c, *spot(f, 6.85, 0.55), "height", pos="right")
    c.arrow(spot(f, 6.3, 0.22), spot(f, 5.92, 0.07), color=DISTURB, width=1.0)
    words(c, *spot(f, 6.32, 0.27), "tail", DISTURB)
    model(c, 13.0, 8.6)
