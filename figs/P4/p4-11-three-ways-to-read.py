"""P4, Chapter 11, fig:hel-three-ways-to-read. Eight invented points, read as a curve and as two straight lines."""

from _p4_11 import FORWARD, FULL, GREY, UNDER, USED, frame, np, page, rings

from chb.figlib import figure

V, K, U = 100, 20, 3
S = np.array([2, 4, 8, 15, 30, 60, 120, 200.0])
R = V * S / (K + S) + np.array([-2.1, 2.6, -1.7, 3.4, -3.0, 1.2, -1.4, 0.9])          # invented chance errors


def line(x, y):
    slope, start = np.polyfit(x, y, 1)
    return slope, start


def curve_fit():
    best = min(((float(np.sum((R - v * S / (k + S)) ** 2)), v, k) for v in np.arange(90, 110, 0.1) for k in np.arange(12, 30, 0.1)))
    return best[1], best[2]


a, b = line(S, S / R)
d, e = line(1 / S, 1 / R)
READ = (curve_fit(), (1 / a, b / a), (1 / e, d / e))


@figure("p4-11-three-ways-to-read", size=(FULL, 2.7), kind="graph",
        alt="Three graphs of the same eight invented points, each with a bar. Left, the curve: all bars are equally long. Middle, a straight line, with "
            "longer bars on the right. Right, a straight line where the point of the smallest rate sits far out with a bar as long as the "
            "rest of the graph.")
def read(c):
    page(c, FULL, 2.7)
    y0, y1 = 1.75, 5.3
    boxes = ((0.85, 4.0), (5.45, 8.35), (9.95, 12.65))
    specs = (((0, 200), (0, 120), "[\\mathrm{S}]", "r", (0, 100, 200), (0, 50, 100), None, None, S, R, R - U, R + U, lambda x: V * x / (K + x), 0),
             ((0, 200), (0, 2.5), "[\\mathrm{S}]", "[\\mathrm{S}]/r", (0, 100, 200), (0, 1, 2), None, None, S, S / R, S / (R + U), S / (R - U),
              lambda x: (K + x) / V, 0),
             ((0, 0.55), (0, 0.24), "1/[\\mathrm{S}]", "1/r", (0, 0.25, 0.5), (0, 0.1, 0.2), None, None, 1 / S, 1 / R, 1 / (R + U), 1 / (R - U),
              lambda x: 1 / V + K / V * x, 0))
    fits = (lambda x: READ[0][0] * x / (READ[0][1] + x), lambda x: a * x + b, lambda x: d * x + e)
    for i, ((x0, x1), sp) in enumerate(zip(boxes, specs, strict=True)):
        f = frame(c, sp[0], sp[1], (x0, y0, x1, y1))
        f.axes(sp[2], sp[3], "", "", xticks=sp[4], yticks=sp[5], over=0.25)
        end = sp[0][1]
        f.curve(sp[12], 0, end, color=GREY, width=1.0, dash="dashed")
        f.curve(fits[i], 0, end, color=FORWARD)
        for x, lo, hi in zip(sp[8], sp[10], sp[11], strict=True):
            c.segment(f(x, lo), f(x, min(hi, sp[1][1])), color=USED, width=1.1, layer=UNDER)
        rings(c, f, sp[8], sp[9], r=1.8)
        v, k = READ[i]
        c.text(((x0 + x1) / 2, 6.35), ("the curve", "S over r", "one over r")[i], pos="center")
        c.label(((x0 + x1) / 2 + 0.1, 0.55), f"r_\\mathrm{{max}} = {v:.0f},\\ K_\\mathrm{{M}} = {k:.0f}", pos="center", color=FORWARD)


