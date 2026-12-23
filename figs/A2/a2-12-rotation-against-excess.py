"""A2, Chapter 12, fig:hnd-rotation. The rotation of carvone against the share of the (S) hand, with the four samples of ex:hnd-angle."""

from _a2_12 import FULL, ONE, OTHER, figure, it, page, words

PURE = 61.0                                              # degrees, the size for a pure hand
AT = {-54.9: (0.2, -0.32, "right"), -48.8: (0.75, -0.12, "right"), -30.5: (0.2, -0.27, "right"), -12.2: (0.16, -0.47, "center")}   # where the words stand
READ = tuple(AT)


@figure("a2-12-rotation-against-excess", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A graph. Across: the share of the S hand from 0 to 100 percent. Up: the rotation from minus 61 to plus 61 degrees. A straight line rises from corner to corner "
            "and is zero at 50 percent. Four marks lie on it at shares of 5, 10, 25 and 40 percent.")
def rotation(c):
    page(c, FULL, 2.9)
    x0, x1, y0, y1 = 2.0, 11.6, 1.45, 6.7
    x = lambda s: x0 + s / 100 * (x1 - x0)
    y = lambda a: (y0 + y1) / 2 + a / 70 * (y1 - y0) / 2
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color="ink", width=0.7)
    c.segment((x0, y(0)), (x1, y(0)), color="muted", width=0.7, dash="dashed")
    c.segment((x(50), y0), (x(50), y(0)), color="muted", width=0.7, dash="dashed")
    for s in range(0, 101, 20):
        c.tick((x(s), y0), (0, 1), length=5)
        c.label((x(s), y0), str(s), pos="below", gap=3.4, tick=True)
    for a in (-60, -30, 0, 30, 60):
        c.tick((x0, y(a)), (1, 0), length=5)
        c.label((x0, y(a)), f"{a}" if a <= 0 else f"+{a}", pos="left", gap=3.4, tick=True)
    c.segment((x(0), y(-PURE)), (x(100), y(PURE)), color="accent", width=1.6)
    for a in READ:
        share = 50 * (1 + a / PURE)
        c.circle((x(share), y(a)), 0.1, color="ink", fill="ink")
        across, down, side = AT[a]
        words(c, x(share) + across, y(a) + down, f"{a:.1f}°".replace("-", "−"), pos=side)
    assert [round(50 * (1 - a / PURE)) for a in READ] == [95, 90, 75, 60]
    words(c, x0 + 0.1, y(-PURE) + 0.62, it("R"), ONE, pos="right")
    words(c, x1 - 0.2, y(PURE) - 0.75, it("S"), OTHER, pos="left")
    words(c, x(50) - 0.15, y(0) + 0.3, "one to one", "mutedtext", pos="left")
    words(c, (x0 + x1) / 2, 0.4, rf"share of the {it('S')} hand in \%")
    words(c, x0, 7.05, r"$[\alpha]$ in degrees", pos="right")
