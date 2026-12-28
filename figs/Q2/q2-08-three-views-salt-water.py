"""Q2, Chapter 8, fig:sur-salt-in-a-glass. An ion in water: what you see, molecules, and a formula."""
from _q2_08 import BAD, FULL, MINUS, SEA, STRUT, card, figure, ion, lines, math, page, tint, water


@figure("q2-08-three-views-salt-water", size=(FULL, 3.0), kind="three-views",
        alt="Three panels. Left, a glass of water with some salt grains that sink and grow smaller. Middle, one ion with a minus sign and six water molecules around it, each with one hydrogen atom pointed at the ion. Right, a ball with a radius r and a charge q in an even blue field, and the words one charge, one radius, one number.")
def chart(c):
    page(c, FULL, 3.0)
    for x, words in ((2.0, "you see"), (6.7, "molecules"), (11.2, "a model")):
        lines(c, x, 7.2, words, color="muted")
    c.polygon([(0.75, 1.0), (3.25, 1.0), (3.25, 4.9), (0.75, 4.9)], color=None, fill=tint(SEA, 0.8))
    c.path([(0.75, 6.0), (0.75, 1.0), (3.25, 1.0), (3.25, 6.0)], color="ink", width=1.4)
    c.segment((0.75, 4.9), (3.25, 4.9), color=SEA, width=1.4)
    for x, y, s in ((1.7, 6.2, 0.13), (2.2, 5.7, 0.13), (1.9, 5.2, 0.13), (1.5, 4.2, 0.10), (2.4, 3.9, 0.09), (2.0, 3.0, 0.065), (1.6, 2.3, 0.045), (2.5, 2.2, 0.035)):
        c.polygon([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], color="ink", fill="white", width=0.8)
    lines(c, 2.0, 0.45, "salt in a glass", size="footnotesize")
    p = (6.7, 3.7)
    ion(c, p, 0.8, "-", size="small", symbol=r"$\mathrm{Cl}^-$")
    for k in range(6):
        a = 60 * k + 30
        q = (p[0] + 1.72 * math.cos(math.radians(a)), p[1] + 1.72 * math.sin(math.radians(a)))
        water(c, q, a + 180, 0.72)
    lines(c, 6.7, 0.45, "hydrogen side to the ion", size="footnotesize")
    c.polygon([(9.6, 1.0), (12.9, 1.0), (12.9, 6.4), (9.6, 6.4)], color=None, fill=tint(SEA, 0.8))
    m = (11.25, 3.9)
    c.circle(m, 0.95, color=MINUS, fill="white", width=1.3)
    c.arrow(m, (m[0] + 0.95 * math.cos(0.5), m[1] + 0.95 * math.sin(0.5)), color="ink", width=1.1)
    c.text((m[0] + 0.32, m[1] + 0.42), "$r$", pos="center", gap=0)
    c.text((m[0] - 0.3, m[1] - 0.3), "$q$", pos="center", gap=0, color=MINUS)
    c.text((m[0], 1.7), r"$\varepsilon_\mathrm{r}$", pos="center", gap=0)
    lines(c, 11.25, 0.45, "three numbers", size="footnotesize")
