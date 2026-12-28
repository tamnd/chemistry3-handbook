"""T4, Chapter 11, fig:btx-check-too-much-propanone. Check question: four answers of the manager."""

from _t4_11 import ENERGY, FULL, GREY, MASS, OXY, RING, ROUND, arrow, figure, hexa, math, page, tint, words

H = 2.7


@figure("t4-11-check-too-much-propanone", size=(FULL, H), kind="drawing",
        alt="Four cards. A: sell the propanone as fuel. B: turn it back into propene with hydrogen. C: put another branch on the ring, so that butanone comes instead. D: run the plant at half speed.")
def draw(c):
    page(c, FULL, H)
    for k, (n, lines) in enumerate((("A", ["sell it cheap,", "or as fuel"]), ("B", ["turn it back", "into propene"]), ("C", ["put another branch", "on the ring"]), ("D", ["run the plant", "at half speed"]))):
        x = 1.72 + 3.38 * k
        c.rounded_rect(x - 1.58, 0.15, x + 1.58, 6.65, 0.12, color=GREY, width=0.9, fill="#ffffff")
        c.circle((x, 6.05), 0.32, color="ink", width=1.0, fill=tint(MASS, 0.75))
        c.text((x, 6.05), n, pos="center", gap=0)
        words(c, x, 1.1, lines)
    x, y = 1.72, 3.5                                                       # a flame over a dish
    for s, ink in ((1.0, "#D9480F"), (0.55, "#F59F00")):
        c.path([(x + 1.0 * s * u, y - 0.5 + 1.25 * s * v) for u, v in ((0, 0), (-0.38, 0.22), (-0.36, 0.6), (-0.12, 0.85), (-0.02, 1.3), (0.2, 0.95), (0.38, 0.6), (0.34, 0.2))], closed=True,
               color=ink, width=0.9, fill=tint(ink, 0.35))
    c.path([(x - 0.8, y - 0.6), (x - 0.55, y - 1.0), (x + 0.55, y - 1.0), (x + 0.8, y - 0.6)], closed=True, width=1.1, fill=tint(GREY, 0.6))
    x = 1.72 + 3.38
    pts = lambda a, b: [(x + 0.95 * math.cos(math.radians(a + (b - a) * i / 30)), y + 0.95 * math.sin(math.radians(a + (b - a) * i / 30))) for i in (*range(24), 30)]     # noqa: E731
    arrow(c, pts(160, 20), "round")
    arrow(c, pts(-20, -160), "round")
    words(c, x, y + 1.35, "propene", colour=ROUND)
    words(c, x, y - 1.35, "propanone", colour=ROUND)
    x += 3.38
    at = hexa(c, x, y - 0.35, 0.55, turn=30, colour=RING, width=1.6)
    c.path([at(90), at(90, 0.5), (at(90, 0.5)[0] + 0.45, at(90, 0.5)[1] + 0.27), (at(90, 0.5)[0] + 0.9, at(90, 0.5)[1])], color=OXY, width=1.7)
    c.segment(at(90, 0.5), (at(90, 0.5)[0] - 0.45, at(90, 0.5)[1] + 0.27), color=OXY, width=1.7)
    x += 3.38                                                              # a dial at half
    c.path([(x + 0.95 * math.cos(math.radians(a)), y - 0.5 + 0.95 * math.sin(math.radians(a))) for a in range(180, -1, -6)], width=1.3)
    c.segment((x - 0.95, y - 0.5), (x + 0.95, y - 0.5), width=1.3)
    for a in range(0, 181, 45):
        u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
        c.segment((x + 0.8 * u, y - 0.5 + 0.8 * v), (x + 0.95 * u, y - 0.5 + 0.95 * v), width=1.0)
    arrow(c, [(x, y - 0.5), (x, y + 0.25)], colour=ENERGY, width=1.8)
