"""F5, Chapter 5, Section 2, first half: one number for a plot, one step, two steps by hand, and the lists of the step."""

from _f5_05 import CHOSEN, FULL, GOOD, LOST, PAPER, RAW, STRUT, T4, T21, Y4, Y21, card, figure, frame, np, page, rings, row, tint, total

MODEL = lambda t, k: np.exp(-k * t)                        # noqa: E731


def s4(k):
    return total(lambda t: np.exp(-k * t), T4, Y4)


def step4(k):
    j, r = -T4 * np.exp(-k * T4), Y4 - np.exp(-k * T4)
    return float((j * r).sum() / (j * j).sum())


K1 = 0.3 + step4(0.3)
K2 = K1 + step4(K1)
TABLE = (0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0)
assert [f"{s4(k):.3f}" for k in TABLE] == ["0.243", "0.085", "0.018", "0.002", "0.014", "0.074", "0.146"]
assert f"{K1:.3f} {K2:.3f} {s4(0.3):.4f} {s4(K1):.4f}" == "0.460 0.496 0.0846 0.0036"


@figure("f5-05-squares-to-a-number", size=(FULL, 2.4), kind="graph",
        alt="Four invented points at 1, 0.6, 0.4 and 0.2 and the curve for k 0.3, which runs above the last three. From each of these a square hangs between the point and the curve, "
            "with sides of 0.141, 0.149 and 0.207. An arrow leads to the sum of the areas, S 0.0846.")
def squares(c):
    page(c, FULL, 2.4)
    f = frame(c, (0, 3.6), (0, 1.05), (0.95, 0.85, 8.6, 5.3))
    f.axes("t", r"\text{signal}", "min", "", xticks=range(4), yticks=(0, 0.5, 1))
    for t, y in zip(T4[1:], Y4[1:], strict=True):
        a, b = f(t, y), f(t, float(np.exp(-0.3 * t)))
        d = b[1] - a[1]
        c.polygon([tuple(a), (a[0] + d, a[1]), (a[0] + d, b[1]), tuple(b)], fill=tint(LOST, 0.7), color=LOST, width=1.0)
    f.curve(lambda t: np.exp(-0.3 * t), 0, 3.6, color=CHOSEN)
    rings(c, f, T4, Y4, color="ink")
    c.text(f(1.2, 0.93), STRUT + "curve for $k$ = 0.3", pos="right", gap=0, color=CHOSEN)
    c.text(f(0.12, 0.13), STRUT + "points: invented", pos="right", gap=0, color=RAW)
    c.arrow((9.2, 3.1), (9.9, 3.1), color="ink", width=1.4)
    for k, w in enumerate(("0", "0.0198", "0.0221", "0.0427")):
        c.text((12.6, 4.75 - 0.55 * k), STRUT + w, pos="left", gap=0, color="muted" if k == 0 else LOST)
    assert [f"{(y - np.exp(-0.3 * t)) ** 2:.4f}" for t, y in zip(T4, Y4, strict=True)] == ["0.0000", "0.0198", "0.0221", "0.0427"]
    c.segment((10.6, 2.75), (12.7, 2.75), color="ink", width=0.9)
    c.text((12.6, 2.4), STRUT + "$S$ = 0.0846", pos="left", gap=0)
    c.text((11.65, 1.6), STRUT + "one number for", color=RAW)
    c.text((11.65, 1.15), STRUT + "the whole plot", color=RAW)


@figure("f5-05-sum-against-k", size=(FULL, 2.3), kind="graph",
        alt="The sum of squares S against k from 0.15 to 1.1. The curve falls steeply from the left, has its lowest place near 0.5 and rises slowly to the right. Seven dots lie on it "
            "at k 0.2, 0.3, 0.4, 0.5, 0.6, 0.8 and 1.0.")
def valley(c):
    page(c, FULL, 2.3)
    f = frame(c, (0, 1.1), (0, 0.3), (1.15, 0.85, 11.4, 5.0))
    f.axes("k", "S", "1/min", "", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0), yticks=(0, 0.1, 0.2, 0.3))
    f.curve(s4, 0.176, 1.1, color="ink", width=1.4)
    for k in TABLE:
        f.point(k, s4(k), color=CHOSEN, r=2.4)
    c.text(f(0.24, 0.24), STRUT + "steep: the curve is far too high", pos="right", gap=0, color=RAW)
    c.text(f(0.8, 0.045), STRUT + "gentle", pos="right", gap=0, color=RAW)
    c.arrow(f(0.497, 0.105), f(0.497, 0.012), color=CHOSEN, width=1.2)
    c.text(f(0.497, 0.13), STRUT + "lowest place, 0.497", color=CHOSEN)


@figure("f5-05-slope-at-the-place", size=(FULL, 2.4), kind="graph",
        alt="The valley of S against k. At k 0.3 a dashed parabola touches the curve. Its lowest point is at 0.460. An arrow leads down from the curve at 0.3 to the parabola's lowest "
            "point, and from there a short line goes to the true curve at 0.460.")
def parabola(c):
    page(c, FULL, 2.4)
    f = frame(c, (0.15, 0.8), (0, 0.18), (1.15, 0.85, 11.4, 5.3))
    f.axes("k", "S", "1/min", "", xticks=(0.2, 0.3, 0.4, 0.5, 0.6, 0.7), yticks=(0, 0.05, 0.1, 0.15))
    j, r = -T4 * np.exp(-0.3 * T4), Y4 - np.exp(-0.3 * T4)

    def believed(k):
        return float(((r - j * (k - 0.3)) ** 2).sum())
    assert abs(believed(0.3) - s4(0.3)) < 1e-12
    lo = next(k for k in np.linspace(0.15, 0.4, 500) if s4(k) < 0.176)
    f.curve(s4, lo, 0.8, color="ink", width=1.4)
    pa = [k for k in np.linspace(0.15, 0.8, 600) if believed(k) < 0.176]
    f.curve(believed, pa[0], pa[-1], color=LOST, width=1.3, dash="dashed")
    f.point(0.3, s4(0.3), color=CHOSEN, r=2.8)
    f.point(K1, believed(K1), color=LOST, r=2.0)
    f.point(K1, s4(K1), color=CHOSEN, r=2.8)
    c.arrow(f(0.308, 0.0815), f(K1 - 0.007, believed(K1) + 0.008), color=CHOSEN, width=1.3)
    c.text(f(0.327, 0.097), STRUT + "you stand here, 0.3", pos="right", gap=0, color=CHOSEN)
    c.label(f(0.62, 0.107), r"\text{believed}", pos="left", gap=0, color=LOST)
    c.text(f(0.66, 0.02), STRUT + "true valley", pos="right", gap=0)


@figure("f5-05-two-steps-by-hand", size=(FULL, 2.3), panels=1, kind="graph",
        alt="Three plots with the same four invented points. Left the curve for k 0.300 with arrows of 0.141, 0.149 and 0.207 down to the points, S 0.0846. Middle the curve for k 0.460, much nearer, S 0.0036. "
            "Right the curve for 0.496, S 0.0020, and nothing is left to do.")
def hand(c):
    page(c, FULL, 2.3)
    for i, k in enumerate((0.3, K1, K2)):
        x0 = 0.95 + 4.35 * i
        f = frame(c, (0, 3.3), (0, 1.05), (x0, 0.85, x0 + 3.3, 4.5))
        f.axes("t" if i == 2 else "", r"\text{signal}" if i == 0 else "", "min" if i == 2 else "", "", xticks=range(4), yticks=(0, 0.5, 1), over=0.2,
               yticklabels=None if i == 0 else ("", "", ""))
        for t, y in zip(T4, Y4, strict=True):
            z = float(np.exp(-k * t))
            if abs(z - y) > 0.045:
                c.arrow(f(t, z), f(t, y + 0.02 * (1 if z > y else -1)), color=LOST, width=1.4)
        f.curve(lambda t, k=k: np.exp(-k * t), 0, 3.3, color=CHOSEN)
        rings(c, f, T4, Y4, color="ink")
        c.text((x0 + 3.35, 4.2), STRUT + f"$k$ = {k:.3f}", pos="left", gap=0, color=CHOSEN)
        c.text((x0 + 3.35, 3.68), STRUT + f"$S$ = {s4(k):.4f}", pos="left", gap=0)
        c.text((x0 + 1.7, 5.4), STRUT + ("the start", "after one step", "after two steps")[i], color=RAW)


H, K = np.exp(-0.3 * T4), -T4 * np.exp(-0.3 * T4)
R4 = Y4 - H


def share(a, r):
    return float((a * r).sum() / (a * a).sum())


OWN_K = K - share(H, K) * H
OWN_H = H - share(K, H) * K
assert [f"{a:.3f}" for a in OWN_K] == ["0.817", "-0.135", "-0.649", "-0.887"] and [f"{a:.3f}" for a in OWN_H] == ["1.000", "0.364", "-0.009", "-0.213"]
assert f"{share(OWN_K, R4):.3f} {share(OWN_H, R4):.3f}" == "0.158 -0.005" and f"{share(H, K):.3f}" == "-0.817"


@figure("f5-05-code-of-the-step", size=(FULL, 2.5), kind="drawing",
        alt="Three stations from left to right. First two rows of slopes at the four times: for the height 1, 0.741, 0.549, 0.407 and for k 0, minus 0.741, minus 1.098, minus 1.220. Then own slopes of k, "
            "with the part of the height taken out: 0.817, minus 0.135, minus 0.649, minus 0.887. Then Share with the misses gives the step 0.158 for k.")
def machine(c):
    page(c, FULL, 2.5)

    def column(x, title, values, colour, y=5.0):
        c.text((x, y + 0.62), STRUT + title, color=colour)
        card(c, x - 0.85, y - 2.35, x + 0.85, y + 0.2, color=colour, fill=tint(colour, 0.92))
        for k, v in enumerate(values):
            c.label((x + 0.62, y - 0.18 - 0.6 * k), f"{v:.3f}" if v else "0", pos="left", gap=0)
    column(1.5, "height", H, RAW)
    column(3.5, "k", K, CHOSEN)
    for k in range(4):
        c.label((0.35, 4.82 - 0.6 * k), str(k), pos="center", color=RAW)
    c.text((0.35, 5.62), STRUT + "$t$", color=RAW)
    c.arrow((4.5, 3.9), (6.0, 3.9), color="ink", width=1.4)
    column(7.0, "own slope of k", OWN_K, CHOSEN)
    c.arrow((8.0, 3.9), (9.5, 3.9), color="ink", width=1.4)
    column(10.45, "misses", R4, LOST)
    card(c, 11.85, 3.35, 13.4, 4.45, color=GOOD, fill=tint(GOOD, 0.9))
    c.text((12.62, 4.13), STRUT + "step")
    c.label((12.62, 3.66), "0.158", pos="center")
    c.arrow((11.35, 3.9), (11.8, 3.9), color="ink", width=1.4)
    for x, words, sub in ((2.5, "allSlopes", ""), (7.0, "own", ""), (10.45, "Share", "")):
        card(c, x - 1.3, 1.15, x + 1.3, 1.85, color="muted", fill=PAPER)
        row(c, x - 0.095 * len(words), 1.5, words)
    c.text((2.5, 0.65), STRUT + "how fast the curve rises", color=RAW)
    c.text((7.0, 0.65), STRUT + "height taken out", color=RAW)
    c.text((10.75, 0.65), STRUT + "divide the two sums", color=RAW)


assert MODEL and T21.size == Y21.size
