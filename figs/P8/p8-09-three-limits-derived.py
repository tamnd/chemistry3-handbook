"""P8, Chapter 9: volume over area for a ball, a rod and a sheet."""

from _p8_09 import FULL, GREY, HEAD, MAIN, OIL, OILEDGE, figure, math, page, panel, tint, words


def ellipse(x, y, a, b, u=0, v=360, n=60):
    return [(x + a * math.cos(math.radians(u + (v - u) * k / n)), y + b * math.sin(math.radians(u + (v - u) * k / n))) for k in range(n + 1)]


@figure("p8-09-three-limits-derived", size=(FULL, 2.9), kind="drawing",
        alt="Three solids with the radius r. A ball: volume four thirds pi r cubed over area four pi r squared is r over 3. A rod of the length "
            "L: pi r squared L over 2 pi r L is r over 2. A sheet with the thickness 2 r and the side S: 2 r S over 2 S is r. Below "
            "each stands its limit: one third, one half, one.")
def derived(c):
    page(c, FULL, 2.9)
    text = (("ball", r"$\dfrac{\frac43\pi r^3}{4\pi r^2} = \dfrac r3$", r"$p \le \tfrac13$"), ("rod", r"$\dfrac{\pi r^2 L}{2\pi r L} = \dfrac r2$", r"$p \le \tfrac12$"),
            ("sheet", r"$\dfrac{2r\,S}{2S} = r$", r"$p \le 1$"))
    for k, (t, f, lim) in enumerate(text):
        x = 0.15 + 4.45 * k
        panel(c, x, 0.15, x + 4.25, 7.2, t)
        words(c, x + 2.12, 1.95, f)
        words(c, x + 2.12, 0.65, lim, colour=HEAD)
    fill = tint(OIL, 0.6)
    # ball
    c.circle((2.27, 4.75), 1.35, color=HEAD, width=2.2, fill=fill, layer=MAIN)
    c.path(ellipse(2.27, 4.75, 1.35, 0.4, 180, 360), color=OILEDGE, width=0.7)
    c.path(ellipse(2.27, 4.75, 1.35, 0.4, 0, 180), color=OILEDGE, width=0.7, dash="dashed")
    c.path([(2.27, 4.75), (3.22, 5.7)], arrow="<->", color="ink", width=1.1)
    words(c, 2.6, 5.45, "$r$")
    # rod
    x0, x1, y, r = 5.35, 8.1, 4.8, 0.85
    c.path([*ellipse(x0, y, 0.33, r, 90, 270), *ellipse(x1, y, 0.33, r, -90, 90)], closed=True, color=HEAD, width=2.2, fill=fill)
    c.path(ellipse(x1, y, 0.33, r), closed=True, color=GREY, width=0.8, fill=tint(OIL, 0.8))
    c.path([(x1, y), (x1, y + r)], arrow="<->", color="ink", width=1.1)
    words(c, x1 + 0.17, y + 0.25, "$r$")
    c.path([(x0, y - 1.15), (x1, y - 1.15)], arrow="<->", color="ink", width=1.0)
    words(c, (x0 + x1) / 2, y - 1.45, "$L$")
    # sheet
    a, b, h, dx, dy = 9.35, 11.95, 1.15, 0.95, 0.85
    y = 4.0
    c.path([(a, y), (b, y), (b, y + h), (a, y + h)], closed=True, color=OILEDGE, width=0.9, fill=fill)
    c.path([(b, y), (b + dx, y + dy), (b + dx, y + dy + h), (b, y + h)], closed=True, color=OILEDGE, width=0.9, fill=tint(OIL, 0.45))
    c.path([(a, y + h), (b, y + h), (b + dx, y + h + dy), (a + dx, y + h + dy)], closed=True, color=HEAD, width=2.2, fill=tint(HEAD, 0.75))
    c.segment((a, y), (b, y), color=HEAD, width=2.2)
    c.path([(a + 0.5, y + 0.02), (a + 0.5, y + h - 0.02)], arrow="<->", color="ink", width=1.1)
    words(c, a + 0.9, y + h / 2, "$2r$")
    words(c, (a + b + dx) / 2, y + h + dy / 2, "$S$")
