"""P4, Chapter 11, fig:hel-from-one-to-zero. Three gases on a metal, with the readings of hinshelwood1929, pages 201 to 205."""

from _p4_11 import FORWARD, FULL, USED, dots, frame, math, np, page

from chb.figlib import figure

N2O = ((0, 0), (15, 16.5), (30, 32), (53, 50), (65, 57), (80, 65), (100, 73), (120, 78))
SBH3 = (1, .940, .884, .830, .779, .731, .683, .637, .592, .549, .509, .467, .428, .392, .359, .327, .295, .266, .238, .212, .189, .166, .144,
        .123, .108, .093, .080)
NH3 = ((0, 200), (500, 141), (1000, 88))                                                # mm


def left(k, b, n=300):
    """Times against what is left, from ln(1/y) + b(1 - y) = kt. b is K times the pressure at the start."""
    y = np.linspace(1, 0.05, n)
    return (np.log(1 / y) + b * (1 - y)) / k, 100 * y


K1 = math.log(2) / 53
STIB = (0.160, 1.86)
B = 0.1456                                                                              # per mm, from the half-lives of ammonia
half = lambda p: math.log(2) + B * p / 2
assert round(half(200) / half(50), 2) == 3.52 and 1.8 < half(100) / half(50) < 1.95
KN = np.mean([(math.log(200 / p) + B * (200 - p)) / t for t, p in NH3[1:]])
t, y = left(*STIB)
assert max(abs(np.interp(i, t, y) - 100 * v) for i, v in enumerate(SBH3)) < 0.9


@figure("p4-11-from-one-to-zero", size=(FULL, 2.4), kind="graph",
        alt="Three graphs of what is left, in percent, against the time. Left, nitrous oxide on gold: a curve that gets flatter, with points at 0 to "
            "120 minutes. Middle, stibine on antimony: a curve that is bent less, with 27 points. Right, ammonia on tungsten: nearly a straight "
            "line, with three points.")
def three(c):
    page(c, FULL, 2.4)
    specs = (("order one", (0, 120), range(0, 121, 40), "min", [p[0] for p in N2O], [100 - p[1] for p in N2O], left(K1, 0)),
             ("in between", (0, 30), range(0, 31, 10), "min", range(27), [100 * v for v in SBH3], left(*STIB)),
             ("order near zero", (0, 1500), range(0, 1501, 500), "s", [p[0] for p in NH3], [p[1] / 2 for p in NH3],
              left(KN, 200 * B)))
    names = ("\\mathrm{N_2O}\\text{ on gold}", "\\mathrm{SbH_3}\\text{ on antimony}", "\\mathrm{NH_3}\\text{ on tungsten}")
    for i, (words, xr, ticks, unit, xs, ys, (ts, vs)) in enumerate(specs):
        x = 0.95 + 4.55 * i
        f = frame(c, xr, (0, 100), (x, 1.0, x + 2.55, 4.3))
        f.axes("t", "\\text{left}" if i == 0 else "", unit, "\\%" if i == 0 else "", xticks=ticks, yticks=(0, 50, 100), over=0.25)
        ok = ts <= xr[1]
        f.curve((ts[ok], vs[ok]), color=FORWARD)
        dots(c, f, xs, ys, USED, 1.5)
        c.label((x + 1.27, 5.75), names[i], pos="center")
        c.text((x + 1.27, 5.3), words, pos="center", color="muted")
