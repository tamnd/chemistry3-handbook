"""Q1, Chapter 8, fig:hli-split-the-pair, the still picture of interactive/split-the-pair: the energy against the split, helium and the hydride ion."""

from _q1_08 import INK, NEXT, TOTAL, XH, XHE, frame, page, split, text

from chb.figlib import figure

H = 2.9


@figure("q1-08-split-the-pair", size=(NEXT, H), kind="graph",
        alt="Two graphs of the energy in hartree against the split. Left, helium: the curve starts at minus 2.848, has its lowest point, minus 2.876, at a split of 0.30, and rises. "
            "Right, H minus: the curve starts at minus 0.473, above a dashed line at minus 0.5, crosses it and has its lowest point, minus 0.513, at 0.57.")
def pair(c):
    page(c, NEXT, H)
    for x0, z, x, end, yr, ticks, name in ((1.45, 2, XHE, 0.6, (-2.89, -2.80), (-2.88, -2.86, -2.84, -2.82, -2.80), "helium"),
                                           (8.0, 1, XH, 0.8, (-0.525, -0.46), (-0.52, -0.50, -0.48, -0.46), r"$\mathrm{H}^-$")):
        f = frame(c, (0, end), yr, (x0, 0.95, x0 + 3.95, 6.2))
        f.axes(r"\mathrm{split}", "E", "", r"\mathit{E}_\mathrm{h}", xticks=[0.2 * i for i in range(round(end / 0.2) + 1)], yticks=ticks, yticklabels=[f"{t:.2f}" for t in ticks], over=0.3)
        top = end
        while split(top, z)[0] > yr[1]:
            top -= 0.005
        f.curve(lambda s, z=z: split(s, z)[0], 0, top, color=TOTAL, width=2.0)
        if z == 1:
            c.path([f(0, -0.5), f(0.8, -0.5)], color=INK, width=1.0, dash="dashed")
            text(c, *f(0.78, -0.5), r"$\mathrm{H} + \mathrm{e}^-$", INK, "above left", gap=2)
        e = split(x, z)[0]
        c.point(f(x, e), r=2.8, color=INK)
        text(c, *f(x, e), f"${e:.3f}$", INK, "below", gap=5)
        text(c, x0 + 2.4, 6.55, name, INK, "center")
