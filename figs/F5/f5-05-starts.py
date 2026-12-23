"""F5, Chapter 5, Section 3: starting values with a ruler, the high plain, and a wave with many valleys."""

from _f5_05 import CHOSEN, FULL, LOST, RAW, SOFT, STRUT, T21, Y21, cross, figure, frame, np, page, pluses, rings, tint, total

NOISE = (0.004, -0.008, 0.01, 0.003, -0.009, 0.007, -0.004, 0.009, -0.006, -0.002, 0.008, -0.007, 0.004, 0.005, -0.006, 0.002, -0.003)
T17 = np.arange(17.0)
Y17 = 0.10 + 0.72 * np.exp(-0.231 * T17) + np.array(NOISE)


@figure("f5-05-read-the-start", size=(FULL, 2.6), kind="graph",
        alt="Invented points that fall from 0.82 to 0.10 in 16 minutes. A line at the top marks the start 0.82, a line at the bottom the end 0.10. A line at half of the way, 0.46, meets the points at 3.0 minutes. "
            "A second, orange line at 0.41, half of the height above zero, meets them at 3.7 minutes and is crossed out.")
def ruler(c):
    page(c, FULL, 2.6)
    f = frame(c, (0, 16), (0, 0.9), (1.1, 0.85, 11.6, 5.8))
    f.axes("t", r"\text{signal}", "min", "", xticks=(0, 3, 6, 9, 12, 15), yticks=(0, 0.2, 0.4, 0.6, 0.8), over=0.2)
    assert abs(0.10 + 0.72 * np.exp(-0.231 * 3.0) - 0.46) < 0.001 and abs(0.10 + 0.72 * np.exp(-0.231 * 3.65) - 0.41) < 0.002
    for y, x1, words in ((0.82, 7.5, "start 0.82"), (0.10, 16, "end 0.10")):
        c.segment(f(0, y), f(x1, y), color=CHOSEN, width=1.0)
        c.text(f(7.7, y) if y > 0.5 else f(12.0, y), STRUT + words, pos="right" if y > 0.5 else "below", gap=0 if y > 0.5 else 3, color=CHOSEN)
    c.segment(f(0, 0.46), f(3.0, 0.46), color=CHOSEN, width=1.0)
    c.arrow(f(3.0, 0.46), f(3.0, 0.005), color=CHOSEN, width=1.2)
    c.arrow(f(6.6, 0.115), f(6.6, 0.805), color=RAW, width=0.9, both=True)
    c.text(f(6.8, 0.6), STRUT + "height of the fall, 0.72", pos="right", gap=0, color=RAW)
    c.text(f(6.8, 0.46), STRUT + "half of the way at 0.46: 3.0 min", pos="right", gap=0, color=CHOSEN)
    c.segment(f(0, 0.41), f(3.65, 0.41), color=LOST, width=1.0, dash="dashed")
    c.segment(f(3.65, 0.41), f(3.65, 0), color=LOST, width=1.0, dash="dashed")
    cross(c, *f(7.05, 0.32), r=0.12, color=LOST)
    c.text(f(7.35, 0.32), STRUT + "half of 0.82: too late", pos="right", gap=0, color=LOST)
    rings(c, f, T17, Y17, color="ink")
    c.text(f(11.9, 0.86), STRUT + "points: invented", pos="right", gap=0, color=RAW)


def s21(k):
    return total(lambda t: np.exp(-k * t), T21, Y21)


assert f"{s21(300):.2f} {s21(20):.2f}" == "2.03 2.00"


@figure("f5-05-flat-far-away", size=(FULL, 2.3), kind="graph",
        alt="S against k on a logarithmic axis from 0.1 to 10,000. A valley with its floor at k 1. To the right the curve climbs to 2.03 and is flat from about 20 to the end. The start 20 stands at the edge of the plain, the start 300 far out on it.")
def flat(c):
    page(c, FULL, 2.3)
    f = frame(c, (-1, 4), (0, 2.6), (1.1, 0.85, 11.4, 4.9))
    f.axes("k", "S", "1/min", "", xticks=(-1, 0, 1, 2, 3, 4), yticks=(0, 1, 2), over=0.2, xticklabels=("0.1", "1", "10", "100", "1000", "10^4"))
    lo = next(x for x in np.linspace(-1, 0, 400) if s21(10 ** x) < 2.55) if s21(0.1) > 2.55 else -1
    f.curve(lambda x: s21(10 ** x), lo, 4, color="ink", width=1.5, n=400)
    for k, colour, words, y in ((20, CHOSEN, "start 20: comes home", 1.25), (300, LOST, "start 300: no step", 1.65)):
        f.point(np.log10(k), s21(k), color=colour, r=2.8)
        c.segment(f(np.log10(k), s21(k) - 0.08), f(np.log10(k), y + 0.13), color=colour, width=0.8)
        c.text(f(np.log10(k) - 0.1, y), STRUT + words, pos="right", gap=0, color=colour)
    c.text(f(2.6, 2.03), STRUT + "2.03 everywhere", pos="above", gap=4, color=RAW)


# ------------------------------------------------------------------------------- a wave with the frequency 0.5
T81 = np.arange(81) * 0.25
W81 = np.sin(np.pi * T81)
FALSE = (0.326, 0.377, 0.428, 0.571, 0.623, 0.673)
ENDS = ((0.33, 0.326), (0.37, 0.377), (0.41, 0.5), (0.42, 0.428), (0.46, 0.5), (0.48, 0.5), (0.52, 0.5), (0.56, 0.571), (0.58, 0.571), (0.62, 0.623))


def heights(f):
    """The best two heights at a frequency, and S."""
    a = np.array([np.sin(2 * np.pi * f * T81), np.cos(2 * np.pi * f * T81)]).T
    h = np.linalg.lstsq(a, W81, rcond=None)[0]
    return h, float(((W81 - a @ h) ** 2).sum())


GRID = np.arange(0.3, 0.7, 0.0005)
SUMS = np.array([heights(x)[1] for x in GRID])
LOW = [float(GRID[i]) for i in range(1, len(GRID) - 1) if SUMS[i] < SUMS[i - 1] and SUMS[i] < SUMS[i + 1]]
assert len(LOW) == 7 and all(min(abs(a - b) for b in LOW) < 0.0008 for a in (*FALSE, 0.5))


@figure("f5-05-many-valleys", size=(FULL, 2.5), kind="graph",
        alt="The sum of squares S against the frequency from 0.3 to 0.7 per second. S lies near 40 almost everywhere. In the middle there is a deep, narrow valley down to zero at 0.5. Three small valleys stand on each side, with rings at 0.326, 0.377, 0.428, 0.571, 0.623 and 0.673.")
def valleys(c):
    page(c, FULL, 2.5)
    f = frame(c, (0.3, 0.7), (0, 46), (1.1, 0.85, 11.2, 5.5))
    f.axes(r"\text{frequency}", "S", "1/s", "", xticks=(0.3, 0.4, 0.5, 0.6, 0.7), yticks=(0, 10, 20, 30, 40), over=0.2)
    f.curve((GRID, SUMS), color="ink", width=1.5)
    for x in FALSE:
        f.point(x, heights(x)[1], color=LOST, hollow=True, r=3.0)
    f.point(0.5, 0, color=CHOSEN, r=2.8)
    c.text(f(0.512, 5), STRUT + "the true one, 0.500", pos="right", gap=0, color=CHOSEN)
    c.text(f(0.31, 28), STRUT + "false lowest places", pos="right", gap=0, color=LOST)
    for x in (0.326, 0.377, 0.428):
        c.segment(f(0.31 + 0.6 * (x - 0.31), 31), f(x, heights(x)[1] - 1.8), color=LOST, width=0.6)


@figure("f5-05-ten-starts", size=(FULL, 2.2), kind="graph",
        alt="Two number lines for the frequency from 0.3 to 0.7. Ten starts stand on the upper one, and an arrow leads from each to its end on the lower one. Four blue arrows, from 0.41, 0.46, 0.48 and 0.52, meet at 0.500. The six others end at 0.326, 0.377, 0.428, 0.571 twice and 0.623.")
def ten(c):
    page(c, FULL, 2.2)
    f = frame(c, (0.3, 0.7), (0, 1), (1.6, 1.15, 13.0, 4.15))
    for y, words in ((1, "start"), (0, "end")):
        c.segment(f(0.3, y), f(0.7, y), color="ink", width=1.0)
        c.text((0.15, f(0, y)[1]), STRUT + words, pos="right", gap=0)
        for x in (0.3, 0.4, 0.5, 0.6, 0.7):
            c.tick(f(x, y), (0, 1))
            c.label(f(x, y), f"{x:.1f}", pos="above" if y else "below", size="footnotesize", gap=5, tick=True)
    for a, b in ENDS:
        good = b == 0.5
        c.arrow(f(a, 0.97), f(b, 0.03), color=CHOSEN if good else LOST, width=1.4 if good else 1.1, dash="solid" if good else "dashed")
        f.point(a, 1, color=CHOSEN if good else LOST, r=2.2)
    c.text(f(0.5, 0), STRUT + "four of ten", pos="below", gap=16, color=CHOSEN)
    c.text(f(0.375, 0), STRUT + "false valleys", pos="below", gap=16, color=LOST)
    c.text(f(0.6, 0), STRUT + "false valleys", pos="below", gap=16, color=LOST)


@figure("f5-05-false-wave", size=(FULL, 2.0), kind="graph",
        alt="81 computed points of a wave with ten turns in 20 seconds and a height of 1. The orange curve with the frequency 0.428 has 8.6 turns and only a fifth of the height. It goes with the points at the beginning and at the end and against them in the middle.")
def wave(c):
    page(c, FULL, 2.0)
    h, s = heights(0.428)
    assert f"{s:.1f}" == "37.9"
    f = frame(c, (0, 20), (-1.2, 1.2), (1.1, 0.85, 12.0, 4.4))
    f.axes("t", r"\text{signal}", "s", "", xticks=(0, 5, 10, 15, 20), yticks=(-1, 0, 1), xat=-1.2, over=0.2)
    f.curve(lambda t: np.sin(np.pi * t), 0, 20, color=SOFT, width=0.6, n=800)
    f.curve(lambda t: h[0] * np.sin(2 * np.pi * 0.428 * t) + h[1] * np.cos(2 * np.pi * 0.428 * t), 0, 20, color=LOST, width=1.8, n=600)
    pluses(c, f, T81, W81, r=0.055, width=0.9)


@figure("f5-05-check-start", size=(FULL, 2.2), kind="graph",
        alt="Thirteen invented points that rise from 0 and level off at 0.80 after about 10 minutes. At 2 minutes they stand at 0.40.")
def rise(c):
    page(c, FULL, 2.2)
    f = frame(c, (0, 12), (0, 0.9), (1.1, 0.85, 11.6, 4.7))
    f.axes("t", r"\text{signal}", "min", "", xticks=range(0, 13, 2), yticks=(0, 0.2, 0.4, 0.6, 0.8), over=0.2)
    xs = np.arange(0, 12.1, 1.0)
    e = np.array([0, 0.006, -0.002, -0.007, 0.005, 0.004, -0.006, 0.003, 0.005, -0.004, 0.002, -0.003, 0.002])
    rings(c, f, xs, 0.80 * (1 - np.exp(-0.3466 * xs)) + e, color="ink")
    c.text(f(9.0, 0.12), STRUT + "points: invented", pos="right", gap=0, color=RAW)


assert tint
