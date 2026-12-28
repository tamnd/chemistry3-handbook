"""Q2, Chapter 8, fig:sur-hydrogen-bond-lost. A chloride ion among water molecules, and the same ion in a smooth body."""
from _q2_08 import FULL, SEA, figure, ion, lines, math, page, sea, water


@figure("q2-08-hydrogen-bond-lost", size=(FULL, 3.1), kind="particles",
        alt="Left, a chloride ion with six water molecules. Each points one hydrogen atom at the ion, with a dotted line, and each also holds a water molecule of an outer ring of six. Right, the same ion in a round hole in an even blue body.")
def chart(c):
    page(c, FULL, 3.1)
    p = (3.35, 4.3)
    r1, r2, s = 1.72, 3.05, 0.62
    for k in range(6):
        a = 60 * k + 30
        u = lambda r, t: (p[0] + r * math.cos(math.radians(t)), p[1] + r * math.sin(math.radians(t)))  # noqa: E731
        q, far = u(r1, a), u(r2, a + 26)
        t = math.degrees(math.atan2(far[1] - q[1], far[0] - q[0]))
        c.segment(p, q, color=SEA, width=1.6, dash="dotted")
        c.segment(q, far, color=SEA, width=1.6, dash="dotted")
        water(c, far, t + 180, s)
        water(c, q, a + 180, s)
    ion(c, p, 0.78, "-", symbol=r"$\mathrm{Cl}^-$")
    sea(c, 7.6, 1.2, 13.2, 7.4)
    m = (10.4, 4.3)
    c.circle(m, 0.98, color=SEA, fill="white", width=1.1)
    ion(c, m, 0.78, "-", symbol=r"$\mathrm{Cl}^-$")
    c.text((10.4, 6.5), r"$\varepsilon_\mathrm{r} = 78.4$", pos="center", gap=0)
    c.text((10.4, 2.2), r"$\varepsilon_\mathrm{r} = 78.4$", pos="center", gap=0)
    lines(c, 3.35, 0.5, "partners, one by one")
    lines(c, 10.4, 0.5, "the same all round")
