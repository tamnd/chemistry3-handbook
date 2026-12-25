"""A3, Chapter 8, fig:ppr-bars. Three strips with the bars of the ruler and the scatter of the three."""

from _a3_08 import FIRST, GREY, SECOND, field, lines, math, model, np, page, plot, spot, tint

from chb.figlib import FULL, figure

H = 3.1
SETS = (((0.41, 0.38, 0.43), FIRST), ((0.80, 0.77, 0.82), SECOND))


@figure("a3-08-rf-with-error", size=(FULL, H), kind="graph",
        alt="R_f of two spots on three strips. The lower spot has 0.41, 0.38 and 0.43 with thin bars of about 0.018 and a grey band of 0.025 around the mean 0.41. "
            "The upper one has 0.80, 0.77 and 0.82 with bars of 0.021 and a band of the same width around 0.80.")
def bars(c):
    page(c, FULL, H)
    f = plot(c, (1.5, 1.35, 10.0, 6.8), (0.4, 3.6), (0.3, 0.9), (1, 2, 3), (0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9), "strip", r"$R_\mathrm{f}$")
    for ys, ink in SETS:
        m, s = float(np.mean(ys)), float(np.std(ys, ddof=1))
        a, b = spot(f, 0.4, m - s), spot(f, 3.6, m + s)
        field(c, a[0], a[1], b[0], b[1], tint(GREY, 0.72))
        c.segment(spot(f, 0.4, m), spot(f, 3.6, m), color=GREY, width=1.0, dash="dashed")
        for k, r in enumerate(ys, 1):
            u = r * math.hypot(1 / (60 * r), 1 / 60)
            p, q = spot(f, k, r - u), spot(f, k, r + u)
            c.segment(p, q, color=ink, width=1.3)
            for e in (p, q):
                c.segment((e[0] - 0.1, e[1]), (e[0] + 0.1, e[1]), color=ink, width=1.3)
            c.circle(spot(f, k, r), 0.11, fill=ink if ink == FIRST else "white", color=ink, width=1.3)
        y = spot(f, 3.6, m)[1]
        lines(c, 10.3, y + 0.22, (f"mean {m:.2f}", f"scatter {s:.3f}"), ink, "right")
    y = spot(f, 0, 0.61)[1]
    lines(c, 10.3, y + 0.22, ("a bar: the ruler", "a band: the strips"), "mutedtext", "right")
    model(c, 13.3, 7.4)
