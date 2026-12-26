"""O3, Chapter 6: check real difference."""

from _o3_06 import IN, OUT, math, np, page, tint, words

from chb.figlib import FULL, figure


@figure("o3-06-check-real-difference", size=(FULL, 2.1), aspect="auto", kind="graph",
        alt="Two pictures of a plane of enthalpy and entropy, each with two thin leaning ellipses in dashed boxes. In picture A the two ellipses "
            "cross each other. In picture B they lie side by side and do not touch. In both pictures the boxes overlap.")
def check_real_difference(c):
    page(c, FULL, 2.1)
    u = np.linspace(0, 2 * math.pi, 120)
    shape = lambda x, y: [(x + 1.15 * math.cos(t), y + 1.15 * (0.985 * math.cos(t) + 0.17 * math.sin(t))) for t in u]
    for x0, name, spots in ((0.9, "A", ((2.3, 1.95), (3.05, 2.72))), (7.9, "B", ((2.1, 2.55), (3.15, 2.1)))):
        c.path([(x0, 4.9), (x0, 0.7), (x0 + 5.3, 0.7)], color="ink", width=0.7)
        words(c, x0 + 2.65, 0.33, "enthalpy")
        c.text((x0 - 0.35, 2.75), r"\rotatebox{90}{entropy}", gap=0)
        words(c, x0 + 0.45, 4.6, "\\textbf{" + name + "}")
        for (x, y), colour, dash in zip(spots, (IN, OUT), ("solid", "dash dot")):
            pts = shape(x0 + x, y)
            a, b = np.min(pts, axis=0), np.max(pts, axis=0)
            c.path([tuple(a), (b[0], a[1]), tuple(b), (a[0], b[1])], closed=True, color=colour, width=0.7, dash="dashed")
            c.path(pts, closed=True, fill=tint(colour, 0.6), color=colour, width=1.0)
