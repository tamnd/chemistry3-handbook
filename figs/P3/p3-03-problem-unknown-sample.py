"""P3, Chapter 3, fig:tab-problem-unknown. The simulated readings of an unknown sample."""

from _p3_03 import HEAT, STOCK, line, page, physics, words

from chb.figlib import FULL, figure

W = 0.95 * FULL
R = ((0, 0.000), (60, 0.009), (120, 0.017), (180, 0.026), (240, 0.034), (300, 0.043), (330, 0.872), (360, 1.298), (390, 1.518), (420, 1.632), (480, 1.723),
     (540, 1.751), (600, 1.761), (660, 1.767), (720, 1.772), (780, 1.777), (840, 1.781), (900, 1.785), (960, 1.790))
TM = 345


@figure("p3-03-problem-unknown-sample", size=(W, 3.0), aspect="auto", kind="graph",
        alt="Simulated rise in kelvin against time in seconds. The readings go from 0.000 at 0 s to 0.043 at 300 s, rise fast, and climb slowly from 1.767 at 660 s to 1.790 at "
            "960 s. The time 345 s is marked.")
def unknown(c):
    page(c, W, 3.0)
    d = dict(R)
    s1, s2 = d[300] / 300, (d[960] - d[660]) / 300
    rise = d[660] + s2 * (TM - 660) - (d[300] + s1 * (TM - 300))
    assert round(rise, 3) == 1.693 and round((14280 * rise - 45) / 600, 1) == 40.2 and abs(line(R[:6])[0] - s1) < 2e-5
    f = physics.Frame(c, (0, 1020), (0, 2.1), box=(1.2, 1.1, 12.4, 6.9))
    f.axes("", "", "", "", xticks=(0, 120, 240, 360, 480, 600, 720, 840, 960), yticks=(0, 0.5, 1.0, 1.5, 2.0))
    c.segment(tuple(f(TM, 0)), tuple(f(TM, 2.0)), color="muted", width=0.9, dash="dashed")
    p = f(TM, 2.0)
    c.text((p[0], p[1]), r"$t_\mathrm{m} = 345$ s", pos="above", gap=1)
    for t, y in R:
        c.circle(tuple(f(t, y)), 0.08, n=18, fill=HEAT, color=None)
    for t, dx, dy in ((0, 0.45, 0.35), (300, -0.1, 0.35), (660, 0, -0.4), (960, -0.1, -0.4)):
        q = f(t, d[t])
        words(c, q[0] + dx, q[1] + dy, f"${d[t]:.3f}$", STOCK, size="footnotesize")
    words(c, *f(800, 0.5), "simulated", "mutedtext")
    c.text((0.1, 7.3), r"\strut rise in K", color="mutedtext", pos="right", gap=0)
    words(c, 6.8, 0.35, "time in seconds")
