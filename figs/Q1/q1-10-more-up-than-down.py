"""Q1, Chapter 10, fig:ion-up-and-down. The shifts of both states at 2 bohr against the separate parts, guess and exact."""

from _q1_10 import FILL, GREY, INK, ION, KINETIC, NARROW, POTENTIAL, exact, figure, frame, page, text, upright

H = 2.7
SETS = (("two unchanged functions", ION.two(2.0)[0] + 0.5, ION.two(2.0, 1.0, -1)[0] + 0.5), ("exact", exact(2.0)[0] + 0.5, exact(2.0, 1)[0] + 0.5))
assert [[round(v, 3) for v in s[1:]] for s in SETS] == [[-0.054, 0.339], [-0.103, 0.332]]


@figure("q1-10-more-up-than-down", size=(NARROW, H), kind="graph",
        alt="Two pairs of levels beside a dashed line at zero, the separate atom and proton. Left, two unchanged functions: one level 0.054 below the line and one 0.339 above it. Right, exact: 0.103 below and 0.332 above.")
def shifts(c):
    page(c, NARROW, H)
    f = frame(c, (0, 2), (-0.15, 0.4), (1.5, 0.95, 12.4, 5.9))
    upright(c, f, (-0.1, 0, 0.1, 0.2, 0.3, 0.4), name=r"\mathrm{shift}", over=0.3)
    c.segment(f(0, 0), f(2, 0), color=GREY, width=1.0, dash="dashed")
    text(c, *f(1.0, 0), "separate parts", GREY, "above", gap=3, halo=True)
    for i, (name, down, up) in enumerate(SETS):
        for v, col in ((down, POTENTIAL), (up, KINETIC)):
            c.segment(f(i + 0.18, v), f(i + 0.82, v), color=INK, width=2.4, layer=FILL)
            c.arrow(f(i + 0.32, 0), f(i + 0.32, v), color=col, width=1.4)
            c.label(f(i + 0.32, v / 2), f"{v:+.3f}".replace("+", "{+}").replace("-", "{-}"), pos="right", gap=5, color=col, size="footnotesize")
        text(c, f(i + 0.5, 0)[0], 0.4, name, size="small")
