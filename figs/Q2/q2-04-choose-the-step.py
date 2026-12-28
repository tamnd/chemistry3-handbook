"""Q2, Chapter 4, fig:min-choose-the-step. Three walks with a fixed factor from (-0.75, 0.80). The moving twin is interactive/choose-the-step."""
from _q2_04 import BAD, FULL, HYBRID, MB, STRUT, WAVE, figure, land, lines, page, track

XR, YR = (-1.25, -0.2), (0.62, 1.85)


@figure("q2-04-choose-the-step", size=(FULL, 2.75), kind="graph",
        alt="Three maps of the left valley with a walk from the same start. With the factor 0.0001 the walk creeps to the lowest place in many small steps. With 0.0004 it jumps from side to side and arrives. With 0.0006 it jumps to and fro over the valley and never arrives.")
def chart(c):
    page(c, FULL, 2.75)
    for i, (t, color, words) in enumerate(((0.0001, HYBRID, "319 steps"), (0.0004, "#B45309", "76 steps"), (0.0006, BAD, "never settles"))):
        x0 = 0.2 + 4.42 * i
        path, done = MB.fixed(-0.75, 0.80, t)
        assert done == (t < 0.0005) and (not done or f"{len(path) - 1} steps" == words)
        f = land(c, XR, YR, (x0, 1.3, x0 + 4.22, 1.3 + 4.22 * 1.23 / 1.05), n=80)
        shown = path if done else path[:60]
        assert all(XR[0] < p[0] < XR[1] and YR[0] < p[1] < YR[1] for p in shown)
        track(c, f, shown, color, width=0.9, r=1.3)
        lines(c, x0 + 2.11, 0.9, f"factor {t:.4f}", color=color)
        lines(c, x0 + 2.11, 0.45, words, color="muted")
