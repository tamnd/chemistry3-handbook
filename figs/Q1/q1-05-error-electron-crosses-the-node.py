"""Q1, Chapter 5, fig:hat-error-electron-crosses-the-node. The function u of 2s, crossed out with a ball that jumps, and as one wave."""

from _q1_05 import A0, INK, KINETIC, MOST, RADIAL, cross, electron, frame, np, page, share, text, wave

from chb.figlib import figure

H = 2.3
assert round(100 * share(2, 0, 0, 2 * A0)) == 5


@figure("q1-05-error-electron-crosses-the-node", size=(MOST, H), kind="drawing",
        alt="The same curve two times, a small blue hill and a wide orange valley with a zero at 106 picometres. Left, crossed out: a ball jumps from the hill over the zero into the valley. Right: the curve is marked as one function, with 5 per "
            "cent inside and 95 per cent outside of the zero.")
def jump(c):
    page(c, MOST, H)
    for k in (0, 1):
        x = 0.5 + 5.95 * k
        f = frame(c, (0, 800), (-0.65, 0.35), (x, 1.3, x + 5.0, 4.9))
        u = lambda r: float(r / A0 * RADIAL[2, 0](r / A0))
        wave(c, [f(r, u(r)) for r in np.linspace(0, 800, 401)], f(0, 0)[1])
        c.segment(f(0, 0), f(830, 0), color=INK, width=0.6)
        c.segment(f(0, -0.65), f(0, 0.4), color=INK, width=0.6)
        c.point(f(2 * A0, 0), color=INK, r=2.0)
        if k == 0:
            electron(c, *f(55, 0.27), r=0.17)
            c.path([f(85 + 215 * t, 0.29 + 0.4 * t * (1 - t) - 0.17 * t) for t in np.linspace(0, 1, 30)], color=KINETIC, width=1.5, arrow="->")
            electron(c, *f(325, 0.08), r=0.17)
            cross(c, x + 0.3, 1.3, x + 4.8, 5.2)
            text(c, x + 2.5, 0.6, "a ball that jumps", INK, size="small")
        else:
            text(c, *f(150, 0.1), "106 pm", INK, "right", gap=0)
            text(c, *f(40, 0.31), r"5 \% inside", INK, "right", gap=0)
            text(c, *f(330, -0.2), r"95 \% outside", INK, gap=0)
            text(c, x + 2.5, 0.6, "one wave with two parts", INK, size="small")
