"""Q1, Chapter 6, fig:spi-problem-white-dwarf. Sirius B (radius 5630 km) and the Earth (6371 km) to one scale."""

from _q1_06 import BACK, FILL, GREY, INK, KINETIC, MOST, PLUS, SQUARE, math, np, page, text, tint

from chb.figlib import figure

H = 2.6
STAR, EARTH = 5630, 6371
K = 2.3 / EARTH


@figure("q1-06-problem-white-dwarf", size=(MOST, H), kind="drawing",
        alt="Two balls to one scale. Left the star Sirius B, radius 5630 kilometres, with a slice cut open. In the slice full arrows point inward, the weight, and broken arrows point outward, the electrons. Right the Earth, radius 6371 kilometres, a little larger.")
def dwarf(c):
    page(c, MOST, H)
    y = 3.75
    x, r = 3.1, K * STAR
    c.circle((x, y), r, n=120, color=GREY, fill=tint(PLUS, 0.9), width=1.0, layer=BACK)
    a0, a1 = math.radians(-52), math.radians(52)
    c.path([(x, y)] + [(x + r * math.cos(a), y + r * math.sin(a)) for a in np.linspace(a0, a1, 40)], closed=True, color=GREY, fill="white", width=0.9, layer=FILL)
    for i, deg in enumerate((-38, -19, 0, 19, 38)):
        a = math.radians(deg)
        u = (math.cos(a), math.sin(a))
        p, q = (x + 0.95 * r * u[0], y + 0.95 * r * u[1]), (x + 0.45 * r * u[0], y + 0.45 * r * u[1])
        if i % 2 == 0:
            c.arrow(p, q, color=KINETIC, width=1.5)
        else:
            c.arrow(q, p, color=SQUARE, width=1.5, dash="dashed")
    text(c, x + r + 0.15, y + 1.55, "weight", KINETIC, "right", gap=0)
    c.segment((x + r + 0.12, y + 1.5), (x + 0.86 * r * math.cos(math.radians(38)), y + 0.86 * r * math.sin(math.radians(38))), color=KINETIC, width=0.5)
    text(c, x + r + 0.2, y - 1.55, "electrons", SQUARE, "right", gap=0)
    c.segment((x + r + 0.17, y - 1.45), (x + 0.9 * r * math.cos(math.radians(19)), y - 0.9 * r * math.sin(math.radians(19))), color=SQUARE, width=0.5)
    text(c, x, 0.95, "Sirius B, 1.02 Suns", INK, size="small")
    text(c, x, 0.4, "radius 5630 km", INK)
    x = 9.2
    c.circle((x, y), K * EARTH, n=120, color=GREY, fill=tint(GREY, 0.8), width=1.0, layer=BACK)
    text(c, x, 0.95, "Earth", INK, size="small")
    text(c, x, 0.4, "radius 6371 km", INK)
