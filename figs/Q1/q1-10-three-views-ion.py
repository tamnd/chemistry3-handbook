"""Q1, Chapter 10, fig:ion-three-views. What light does to the ion, two protons and one cloud, and the curve of the energy."""

from _q1_10 import FULL, GREY, INK, ION, SQUARE, TOTAL, cloud_map, curve, figure, frame, line, math, np, page, proton, text, tint

H = 2.5
E = curve()


def light(c, x0, x1, y, step, high, color):
    """A train of waves from x0 to x1, with an arrow at its end."""
    xs = np.linspace(x0, x1 - 0.28, 160)
    pts = [(x, y + high * math.sin(2 * math.pi * (x - x0) / step)) for x in xs]
    c.path(pts, color=color, width=1.2)
    c.path([(x1 - 0.28, pts[-1][1]), (x1, y)], color=color, width=1.2, arrow="->")


def small(c, x, y, R=0.36, r=0.36):
    """The ion as a sign: two dark balls in one shell."""
    c.rounded_rect(x - R / 2 - r, y - r, x + R / 2 + r, y + r, r, color=SQUARE, width=0.8, fill=tint(SQUARE, 0.82))
    for s in (-1, 1):
        proton(c, x + s * R / 2, y, 0.09)


@figure("q1-10-three-views-ion", size=(FULL, H), kind="drawing",
        alt="Three panels. What you see: a short wave of violet light meets the ion and leaves a hydrogen atom and a proton that fly apart, and a long red wave passes a second ion that stays whole. "
            "What is there: two dark protons inside one cloud, drawn with lines of equal density. How we write it: the energy as a curve of the distance R with one valley.")
def views(c):
    page(c, FULL, H)
    w, top = 4.2, 5.55
    x = [0.12 + i * (w + 0.31) for i in range(3)]
    for a, words in zip(x, ("what you can see", "what is there", "how we write it"), strict=True):
        c.rounded_rect(a, 0.15, a + w, top, 0.15, color="light", width=0.8)
        text(c, a + w / 2, top + 0.4, words, size="small")
    a = x[0]
    light(c, a + 0.2, a + 1.6, 4.1, 0.28, 0.17, "#6D28D9")
    small(c, a + 2.15, 4.1)
    c.circle((a + 3.05, 4.65), 0.27, n=40, color=SQUARE, width=0.8, fill=tint(SQUARE, 0.82))
    proton(c, a + 3.05, 4.65, 0.09)
    c.arrow((a + 3.32, 4.8), (a + 3.95, 5.12), color=INK, width=0.8)
    proton(c, a + 3.05, 3.55, 0.09)
    c.arrow((a + 3.25, 3.45), (a + 3.95, 3.1), color=INK, width=0.8)
    text(c, a + 0.2, 3.15, "short waves:", pos="right", gap=0)
    text(c, a + 0.2, 2.75, "it breaks", pos="right", gap=0)
    light(c, a + 0.2, a + 4.0, 1.55, 0.9, 0.2, "#BE123C")
    small(c, a + 2.1, 1.55)
    text(c, a + 0.2, 0.55, "longer waves pass", pos="right", gap=0)
    a = x[1] + w / 2
    cloud_map(c, (a, 3.0), 0.52, ION.cloud("exact", 2.0), levels=[0.12, 0.06, 0.03, 0.015, 0.0075, 0.00375], n=110)
    for s, name in ((-1, "A"), (1, "B")):
        proton(c, a + s * 0.52, 3.0, 0.13)
        text(c, a + s * 0.52, 2.87, name, pos="below", gap=2, halo=True)
    c.path([(a + 0.75, 1.45), (a + 0.55, 2.15)], color=GREY, width=0.6)
    text(c, a, 1.15, "one electron,", gap=0)
    text(c, a, 0.72, "spread out", gap=0)
    a = x[2]
    f = frame(c, (0.6, 7), (-0.64, -0.42), (a + 0.55, 1.0, a + 3.85, 4.7))
    c.path([f(0.6, -0.64), f(0.6, -0.42) + np.array([0, 0.3])], color=INK, width=0.5, arrow="->")
    c.path([f(0.6, -0.64), f(7, -0.64) + np.array([0.15, 0])], color=INK, width=0.5, arrow="->")
    c.path([f(0.6, -0.5), f(7, -0.5)], color=GREY, width=0.6, dash="dashed")
    line(c, f, E, 0.7, 7, TOTAL, 1.8, n=140)
    c.label(f(0.6, -0.42) + np.array([0, 0.3]), "E(R)", pos="right", gap=4, size="small")
    c.label(f(6.6, -0.64), "R", pos="below", gap=5, size="small")
    c.segment(f(2, -0.64), f(2, -0.6026), color=GREY, width=0.6, dash="dashed")
    c.label(f(2, -0.64), r"105.7\ \mathrm{pm}", pos="below", gap=5, size="footnotesize")
    text(c, *f(4.4, -0.5), "atom + proton", pos="above", gap=3)
