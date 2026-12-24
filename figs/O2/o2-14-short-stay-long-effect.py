"""O2, Chapter 14, fig:ser-stay. Aspirin in the blood over four hours, and changed platelets over ten days, computed from half-lives and a lifetime."""

from _o2_14 import CENTRE, IN, OUT, axes, np, page, words

from chb.figlib import FULL, figure

H = 2.75


@figure("o2-14-short-stay-long-effect", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two graphs side by side. Left, over four hours: two falling curves for half-lives of 15 and 20 minutes, both near zero after two hours. Right, over ten days: a straight line from "
            "100 percent to zero at ten days, and a curve that has 59 percent at 5 days and 35 percent at 10 days.")
def clocks(c):
    page(c, FULL, H)
    y0, high = 1.4, 4.3
    for x0, w, last, ticks, name in ((1.35, 5.0, 4, (0, 1, 2, 3, 4), "time in hours"), (8.0, 5.0, 10, (0, 2, 4, 6, 8, 10), "time in days")):
        for s in (0.5, 1.0):
            c.path([(x0, y0 + high * s), (x0 + w, y0 + high * s)], color="light", width=0.6)
        axes(c, x0, y0, x0 + w + 0.3, y0 + high + 0.5)
        for s in (0, 50, 100):
            words(c, x0 - 0.12, y0 + high * s / 100, f"{s} %", pos="left")
        for t in ticks:
            c.path([(x0 + w * t / last, y0), (x0 + w * t / last, y0 - 0.1)], color="ink", width=0.9)
            words(c, x0 + w * t / last, y0 - 0.38, str(t))
        words(c, x0 + w / 2, 0.4, name)
    t = np.linspace(0, 4, 200)
    for half, ink in ((15, IN), (20, CENTRE)):
        c.path(np.stack([1.35 + 5.0 * t / 4, y0 + high * 0.5 ** (60 * t / half)], axis=1), color=ink, width=1.7)
    words(c, 3.0, 4.2, "half-life 20 min", CENTRE, "right")
    words(c, 3.0, 3.7, "half-life 15 min", IN, "right")
    words(c, 1.55, 6.45, "aspirin in the blood", pos="right")
    t = np.linspace(0, 10, 100)
    c.path([(8.0, y0 + high), (13.0, y0)], color=OUT, width=1.7)
    c.path(np.stack([8.0 + 0.5 * t, y0 + high * 0.9 ** t], axis=1), color=CENTRE, width=1.7)
    for share, ink, dy, side, dx in ((0.9 ** 5, CENTRE, 0.32, "right", 0.05), (0.5, OUT, -0.25, "left", -0.1)):
        p = (10.5, y0 + high * share)
        c.circle(p, 0.09, n=30, color=ink, fill=ink)
        words(c, p[0] + dx, p[1] + dy, f"{100 * share:.0f} %", ink, side)
    words(c, 8.2, 6.45, "changed platelets", pos="right")
    words(c, 11.45, 4.95, "a tenth", CENTRE, "right")
    words(c, 11.45, 4.5, "of the rest", CENTRE, "right")
    words(c, 9.6, 2.35, "ten days each", OUT, "center")
