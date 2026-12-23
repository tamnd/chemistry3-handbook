"""Q1, Chapter 4, fig:vib-check-heavy-water. One hill between two valleys, with the starting heights of a bond O-H and a bond O-D. Not to scale."""

from _q1_04 import FILL, INK, KINETIC, NEAR, PLUS, POTENTIAL, frame, math, np, page, text

from chb.figlib import figure

H = 2.6


def hill(x):
    return 5.2 * math.exp(-((x - 4.3) / 1.25) ** 2) + (0.55 if x > 1.4 else 2.0) * (x - 1.4) ** 2 * math.exp(-0.9 * max(0.0, x - 1.4)) + 0.35


@figure("q1-04-check-heavy-water", size=(NEAR, H), kind="graph",
        alt="A valley at the left and one hill to the right of it. In the valley lie two levels: the bond of oxygen and hydrogen begins higher, and the bond of oxygen and heavy hydrogen begins lower. An arrow goes up from each "
            "level to the height of the top of the hill, and the arrow of the lower level is the longer one.")
def heavy(c):
    page(c, NEAR, H)
    f = frame(c, (0, 7.4), (0, 6.6), (0.7, 0.6, 11.0, 5.9))
    f.axes(r"\mathrm{way\ of\ the\ reaction}", r"\mathrm{energy}", xticks=(), yticks=(), over=(0.05, 0.3))
    xs = np.linspace(-0.35, 7.0, 400)
    pts = [f(x, hill(x)) for x in xs if hill(x) < 6.4 and x > 0]
    c.path(pts, color=POTENTIAL, width=2.0, layer=FILL)
    top = max(hill(x) for x in xs if x > 3)
    c.segment(f(0.3, top), f(4.4, top), color=INK, width=0.6, dash="dashed")
    for e, x, col, words in ((1.75, 1.75, PLUS, "O−H"), (1.1, 1.05, KINETIC, "O−D")):
        inside = [u for u in xs if u < 3.2 and hill(u) <= e]
        c.segment(f(max(0, inside[0]), e), f(inside[-1], e), color=col, width=1.8)
        c.arrow(f(x, e), f(x, top), color=col, width=1.4)
        text(c, *f(x, 3.9), words, col, "right" if words == "O−H" else "left", gap=4)
    text(c, *f(4.3, top), "top of the hill", INK, "above", gap=4)
