"""O3, Chapter 6: three views pass."""

from _o3_06 import FILL, GREY, IN, PASS, RULED_OUT, WATER, dots, flask, letter, math, page, tint, words

from chb.figlib import FULL, figure


@figure("o3-06-three-views-pass", size=(FULL, 2.3), aspect="auto", kind="three-views",
        alt="Three frames. (a) What you see: a flask in a warm bath. (b) What the particles do: a flat molecule of three rings, with a small ring above its middle, and two dotted half bonds between them. (c) "
            "What the symbols say: a level for the start, a level for the pass, and an arrow between them with the sign Delta G double dagger.")
def three_views_pass(c):
    page(c, FULL, 2.3)
    for k, t in enumerate(("(a) what you see", "(b) what the particles do", "(c) what the symbols say")):
        x = 0.15 + 4.5 * k
        c.rounded_rect(x, 0.75, x + 4.22, 5.65, 0.06, color=GREY, width=0.7)
        words(c, x + 2.12, 0.35, t)
    # a flask in a bath
    c.polygon([(0.75, 1.3), (3.8, 1.3), (3.8, 2.75), (0.75, 2.75)], fill=tint(WATER, 0.82), color=None, layer=FILL)
    c.path([(0.75, 3.1), (0.75, 1.3), (3.8, 1.3), (3.8, 3.1)], color="ink", width=1.2)
    flask(c, 2.0, 1.6, 2.6, "#FDE68A", 0.55)
    c.segment((3.35, 1.75), (3.35, 4.6), color=RULED_OUT, width=2.0)
    c.circle((3.35, 1.75), 0.1, fill=RULED_OUT, color=RULED_OUT)
    words(c, 2.3, 5.2, "a warm bath")
    # 9,10-dimethylanthracene with maleic anhydride above its middle ring, seen from the side and a little from above
    a, b = math.radians(-24), math.radians(24)
    def on(p):
        x, y, z = p                                                    # x: on the line of the three rings, y from C9 to C10, z up
        u, v = x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)
        return 6.7 + 0.47 * u, 2.45 + 0.55 * (z * math.cos(b) + v * math.sin(b))
    ring = lambda m: [(m + 1.4 * math.sin(math.radians(60 * k)), 1.4 * math.cos(math.radians(60 * k)), 0) for k in range(6)]
    for m in (-2.42, 0, 2.42):
        c.path([on(p) for p in ring(m)], closed=True, color="ink", width=1.2)
    for s in (1, -1):
        c.segment(on((0, 1.4 * s, 0)), on((0, 2.85 * s, -0.35)), color="ink", width=1.2)
    p, q = (0, 0.7, 2.1), (0, -0.7, 2.1)
    e, f, o = (-1.15, 1.15, 3.0), (-1.15, -1.15, 3.0), (-1.85, 0, 3.5)
    c.path([on(p), on(q), on(f), on(o), on(e)], closed=True, color=IN, width=1.4)
    for u, v in ((e, (-1.35, 2.25, 3.25)), (f, (-1.35, -2.25, 3.25))):
        c.segment(on(u), on(v), color=IN, width=1.4)
        letter(c, *on(v), "O", IN, 0.15)
    letter(c, *on(o), "O", IN, 0.15)
    dots(c, on(p), on((0, 1.4, 0)), PASS, 6, 0.04)
    dots(c, on(q), on((0, -1.4, 0)), PASS, 6, 0.04)
    words(c, 6.76, 5.2, "two half bonds", PASS)
    # a height
    c.segment((9.55, 1.75), (10.75, 1.75), color="ink", width=2.0)
    c.segment((11.2, 4.35), (12.4, 4.35), color=PASS, width=2.0)
    c.path([(10.75, 1.75), (11.2, 4.35)], color=GREY, width=0.8, dash="dashed")
    c.arrow((11.8, 1.75), (11.8, 4.25), color=PASS, width=1.1)
    c.segment((10.75, 1.75), (12.4, 1.75), color=GREY, width=0.6, dash="dotted")
    words(c, 12.0, 3.0, "$\\Delta G^\\ddagger$", PASS, "right")
    words(c, 10.15, 1.35, "start")
    words(c, 11.8, 4.75, "the pass", PASS)
