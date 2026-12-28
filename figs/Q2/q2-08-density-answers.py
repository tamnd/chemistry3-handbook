"""Q2, Chapter 8, fig:sur-density-answers. What a smooth water does to the cloud of acetone, from data/Q2/hydration-12."""
from _q2_08 import FULL, INK, MINUS, PLUS, ball, figure, frame, lines, np, num, page, pl, rows, tint

LEVELS = (0.5, 2, 6)


@figure("q2-08-density-answers", size=(FULL, 3.2), kind="orbital", alt="TODO")
def chart(c):
    page(c, FULL, 3.2)
    d = {(int(r["along_the_double_bond_pm"]), int(r["across_pm"])): float(r["change_electrons_per_nm3"]) for r in rows("Q2", "hydration-12", "extract", "density.csv")}
    f = frame(c, (-300, 300), (-250, 350), (0.6, 0.35, 8.1, 7.85))
    top, low = max(d.values()), min(d.values())
    print("largest %.2f smallest %.2f" % (top, low), [k for k, v in d.items() if v in (top, low)])
    for sign, col in ((1, MINUS), (-1, PLUS)):
        for i, level in enumerate(LEVELS):
            for line in pl.contour(lambda x, y: sign * d[10 * round(x / 10), 10 * round(y / 10)], (-400, 400, -400, 400), level + 1e-7, 80):
                p = [f(b, a) for a, b in line]                    # the double bond points up
                if len(p) > 3 and all(0.3 < x < 8.4 and 0.1 < y < 8.1 for x, y in p):
                    c.polygon(p, color=col, fill=tint(col, (0.85, 0.6, 0.3)[i]), width=0.5)
    atoms = [(r["symbol"], [float(r[k]) for k in ("x_pm", "y_pm", "z_pm")]) for r in rows("Q2", "hydration-12", "extract", "places.csv") if r["molecule"] == "acetone"]
    x = np.array([p for _, p in atoms])
    u = (x[2] - x[1]) / np.linalg.norm(x[2] - x[1])
    v = x[3] - x[0]
    v -= u * (u @ v)
    v /= np.linalg.norm(v)
    q = [f((p - x[1]) @ v, (p - x[1]) @ u) for p in x]
    for i, j in ((0, 1), (1, 2), (1, 3)):
        c.segment(q[i], q[j], color=INK, width=1.0)
    for i in range(4):
        c.circle(q[i], 0.17, color=INK, fill="white", width=0.7)
        c.text(q[i], atoms[i][0], pos="center", gap=0, halo=False, size="footnotesize")
    lines(c, 8.8, 7.0, "more electrons in water", pos="right", color=MINUS)
    lines(c, 8.8, 3.9, "fewer electrons in water", pos="right", color=PLUS)
    for y, col in ((6.4, MINUS), (3.3, PLUS)):
        for i, level in enumerate(LEVELS):
            c.polygon([(8.9, y - 0.55 * i - 0.16), (9.5, y - 0.55 * i - 0.16), (9.5, y - 0.55 * i + 0.16), (8.9, y - 0.55 * i + 0.16)], color=col, fill=tint(col, (0.85, 0.6, 0.3)[i]), width=0.5)
            lines(c, 9.7, y - 0.55 * i, "above " + num(level, 1 if level < 1 else 0), pos="right")
    lines(c, 8.8, 1.3, "electrons in a cube", "with an edge of 1 nm", pos="right", color="muted", size="footnotesize", step=0.38)
