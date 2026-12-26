"""Q1, Chapter 14, fig:mis-cusp-of-two-electrons. The function of helium against the angle between its two electrons, for four sets."""

from _q1_14 import BETTER, FULL, INK, KINETIC, WALL, electron, frame, math, nucleus, page, read, text, tint

from chb.figlib import figure

H = 3.1
SETS = (("L0", "dashed", 0.45, "s"), ("L1", "dashdotted", 0.3, "s, p"), ("L2", "densely dashed", 0.15, "s, p, d"), ("L4", "solid", 0.0, "s to g"))


@figure("q1-14-cusp-of-two-electrons", size=(FULL, H), kind="graph",
        alt="A graph against the angle from minus 180 to 180 degrees. With s functions only the line is level. With p functions it has a round valley at 0 degrees. With d functions and with functions up to g the valley gets deeper and its bottom narrower, but it stays round. A small drawing shows two electrons at the same distance from a nucleus with the angle between them.")
def cusp(c):
    page(c, FULL, H)
    r = read("cusp")
    x = [q["angle"] for q in r]
    scale = max(q["L4"] for q in r)
    v = {k: [q[k] / scale for q in r] for k, *_ in SETS}
    mid = x.index(0)
    assert max(v["L0"]) - min(v["L0"]) < 1e-4 and v["L0"][mid] > v["L1"][mid] > v["L2"][mid] > v["L4"][mid]
    lo = 0.98 * v["L4"][mid]
    f = frame(c, (-180, 180), (lo, 1.02), (0.6, 1.35, 9.6, 6.9))
    f.axes("", "", xticks=(-180, -90, 0, 90, 180), xticklabels=[r"$-180^\circ$", r"$-90^\circ$", r"$0^\circ$", r"$90^\circ$", r"$180^\circ$"], yticks=(), over=(0.05, 0.2))
    for k, dash, light, words in SETS:
        f.curve((x, v[k]), color=tint(BETTER, light) if light else BETTER, width=2.0 if k != "L4" else 2.3, dash=dash)
    ys = 6.4
    for k, dash, light, words in SETS:
        c.segment((9.95, ys), (10.85, ys), color=tint(BETTER, light) if light else BETTER, width=2.0, dash=dash)
        text(c, 10.95, ys, words, INK, "right", gap=0)
        ys -= 0.55
    a, b = 11.1, 2.1
    nucleus(c, a, b, 0.2, "2+")
    for deg in (90, 35):
        t = math.radians(deg)
        c.segment((a, b), (a + 1.25 * math.cos(t), b + 1.25 * math.sin(t)), color=WALL, width=0.9)
        electron(c, a + 1.25 * math.cos(t), b + 1.25 * math.sin(t), 0.16, INK)
    c.path([(a + 0.7 * math.cos(math.radians(t)), b + 0.7 * math.sin(math.radians(t))) for t in range(35, 91, 5)], color=INK, width=0.9)
    text(c, a + 1.0, b + 1.35, "angle", INK, "right", gap=0)
    text(c, 5.1, 0.45, "angle between the electrons", INK)
    text(c, 0.75, 7.35, "size of the function", INK, "right", gap=0)
