"""Q1, Chapter 5, fig:hat-radial-functions. The six functions R(r) of the table, each with its own height, on one scale of distance for each level."""

from _q1_05 import A0, FULL, INK, NAME, RADIAL, SIX, frame, np, page, text, wave

from chb.figlib import figure

H = 3.5
FAR = {1: 300, 2: 800, 3: 1500}


@figure("q1-05-radial-functions", size=(FULL, H), kind="graph",
        alt="Six small graphs of R against the distance. 1s falls from its largest value. 2s starts high, goes through zero at 106 picometres and has a shallow orange part. 2p starts at zero and has one hill. 3s goes through zero two times. 3p "
            "starts at zero and goes through zero once. 3d starts flat at zero and has one hill.")
def six(c):
    page(c, FULL, H)
    for k, (n, l) in enumerate(SIX):
        x, y = 0.6 + 4.4 * (k % 3), 5.0 - 4.25 * (k // 3)
        g = lambda r, n=n, l=l: float(RADIAL[n, l](r / A0))
        rs = np.linspace(0, FAR[n], 400)
        vs = [g(r) for r in rs]
        top, low = max(vs), min(vs)
        f = frame(c, (0, FAR[n]), (-0.42, 1.0), (x, y, x + 3.5, y + 3.3))
        ticks = {1: (100, 200, 300), 2: (200, 400, 600, 800), 3: (500, 1000, 1500)}[n]
        f.axes("r" if k in (2, 5) else "", "R", "pm", "", xticks=ticks, yticks=(), xat=0, over=(0.15, 0.2), grid=False, xticklabels=("",) * len(ticks))
        for t in ticks:
            c.label(f(t, -0.42), str(t), pos="center", size="footnotesize", gap=0)
        if low < -0.01:
            assert low / top > -0.4
        wave(c, [f(r, v / top) for r, v in zip(rs, vs)], f(0, 0)[1])
        text(c, *f(0.72 * FAR[n], 0.8), NAME[n, l], INK, size="normalsize")
